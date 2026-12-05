import logging

import serial
import serial.tools.list_ports
import json
from time import sleep
import parse
import ctypes
import struct


logger = logging.getLogger(__name__)
plogger = logging.getLogger("progress_logger")


frame_parser = parse.compile(
    "I={frame_index:03d}: [{time_diff:06d}] "
    "G=({gx:+05d}, {gy:+05d}, {gz:+05d}), "
    "A=({ax:+05d}, {ay:+05d}, {az:+05d}) "
    "T={temperature:04d}, P={pressure:08d}"
)
# TODO: this should be generated and synced to data_structures.h!

MAX_FRAMES_PER_PAGE = 12

class DataFrame(ctypes.LittleEndianStructure):
    _pack_ = 1
    _fields_ = [
        ("deltaTime", ctypes.c_uint16),
        ("temperature", ctypes.c_int16),
        ("pressure", ctypes.c_uint32),
        ("gyroAndAcc", ctypes.c_int16 * 6)
    ]

    def __str__(self):
        imu = list(self.gyroAndAcc)
        return (
            f"dt={self.deltaTime:04}ms | "
            f"temp={self.temperature:04} | "
            f"press={self.pressure:08} | "
            f"imu={imu}"
        )

class PageHeader(ctypes.LittleEndianStructure):
    _pack_ = 1
    _fields_ = [
        ("magicNumber", ctypes.c_uint32),
        ("timestamp", ctypes.c_uint32),
        ("pageIndex", ctypes.c_uint32),
        ("flags", ctypes.c_uint8),
        ("nextFrameIndex", ctypes.c_uint8),
        ("crc16", ctypes.c_uint16)
    ]

    def __str__(self):
        flags_str = "| first: " + ("1" if self.flags == 1 else "0") + " | "
        return (
            f"Page #{self.pageIndex} "
            f"(magic=0x{self.magicNumber:08X}, "
            f"ts={self.timestamp}, "
            f"flags={flags_str}, "
            f"frames={self.nextFrameIndex}/12, "
            f"crc=0x{self.crc16:04X})"
        )

class FlashPage(ctypes.LittleEndianStructure):
    _pack_ = 1
    _fields_ = [
        ("header", PageHeader),
        ("frames", DataFrame * MAX_FRAMES_PER_PAGE),
    ]

    def __str__(self):
        lines = [f"=== {self.header} ==="]
        for i in range(0, MAX_FRAMES_PER_PAGE):
            lines.append(f"  [{i:02d}] {self.frames[i]}")

        return "\n".join(lines)

MAGIC_BYTES = struct.pack("<I", 0x1ACFFC1D)
PACKET_SIZE = ctypes.sizeof(FlashPage)

# FTDI Vendor ID
FTDI_VID = 0x0403
STM_VID = 0x0483
STLINKv2_PID = 0x374B
SOP_MARKER = "***SOP***"
EOP_MARKER = "***EOP***"

# Load shared constants
with open("../config/constants.json", "r") as f:
    config = json.load(f)
constants = config["CONSTANTS"]



def find_ports(vid: int, pid: int | None = None):
    """Find all matching serial ports by VID/PID"""
    logger.debug(f"Looking for VID={vid}, PID={pid}")
    matching_ports = []
    
    for port_info in serial.tools.list_ports.comports():
        logger.debug(f"Device: {port_info.device}, #HWID: {port_info.hwid}, #VID: {port_info.vid}, #PID: {port_info.pid}")

        if port_info.vid == vid and pid is not None and port_info.pid == pid:
            matching_ports.append({
                'port': port_info.device,
                'description': port_info.description,
                'hwid': port_info.hwid,
                'vid': port_info.vid,
                'pid': port_info.pid
            })
    
    return matching_ports

class ResponseNotFound(Exception):
    """Expected response not found"""
    pass


def wait_for_a_text_on_serial(serial_instance: serial.Serial,
                              expected_text: str,
                              max_retries: int=10,
                              fatal_fail:bool | None = None) -> bool:
    for try_index in range(0, max_retries):
        try:
            recv_line = serial_instance.readline().decode('utf-8').strip()
        except UnicodeDecodeError as e:
            logger.warning(f"Typical decoding error: we read something not meant to be read. Skipping. Retries left: {max_retries - 1 - try_index}/{max_retries}")
            continue
        logger.debug(f"received: {recv_line}")
        if recv_line == expected_text:
            return True
        if expected_text in recv_line:
            logger.warning(f"Not pure match: {recv_line}, but optimistically passing")
            return True
        else:
            logger.warning(f"Timeout on serial read line when waiting for <<{expected_text}>>, retries left: {max_retries - 1 - try_index}/{max_retries}")
    if fatal_fail:
        raise ResponseNotFound(f"Not found {expected_text}")
    return False


def read_text(serial_instance: serial.Serial):
    serial_instance.write(b'T')
    wait_for_a_text_on_serial(serial_instance=serial_instance, expected_text="MODE=UART_TXT", max_retries=100)
    serial_instance.write(b'L')
    wait_for_a_text_on_serial(serial_instance=serial_instance, expected_text="MEAS=48")
    while True:
        line = serial_instance.readline().decode('utf-8').strip()
        if SOP_MARKER in line:
            logger.debug("Start of page!")
            continue
        elif EOP_MARKER in line:
            logger.debug("End of page!")
            continue
        else:
            res = frame_parser.parse(line)
            if res:
                logger.info(res.named)
            else:
                logger.warning(f"Couldn't parse {line}, skipping...")

class SerialReader:
    def __init__(self, serial_instance: serial.Serial):
        self._ser: serial.Serial = serial_instance
        self._in_buffer = bytearray()
        self._text_buffer = ""

    def read_memory_and_save(self, filename: str):
        # TODO!
        # with open(filename, 'w') as f:
        # self._ser.write(b'J')
        # self._read_binary_and_do_something(lambda x: f.write(x))
        pass

    def read_memory_layout(self, debug_limit: int | None=None):
        self._text_buffer = []
        address = 0x00001100
        pages_size = 2
        def handle(page):
            logger.debug(f"Successfully read page:\n{page}")
        ser.write(struct.pack('<cIHc', b'A', address, pages_size, b'\n'))
        wait_for_a_text_on_serial(serial_instance=self._ser, expected_text="READ_ADDRESS")
        self._read_binary_and_do_something(handle, max_size=pages_size)
        return
        idle = wait_for_a_text_on_serial(serial_instance=self._ser, expected_text="MODE=IDLE", max_retries=10, fatal_fail=False)
        if not idle:
            self._ser.write(b'I')
            wait_for_a_text_on_serial(serial_instance=self._ser, expected_text="MODE=IDLE", max_retries=10,
                                      fatal_fail=True)
        self._ser.write(b'J')
        wait_for_a_text_on_serial(serial_instance=self._ser, expected_text="MODE=READ_STRUCTURE")
        number_of_pages = int(self._ser.readline().decode().strip())
        logger.debug(f"Reading layout of {number_of_pages} pages in external flash...")
        processed_pages = 0
        while True:
            plogger.info(f"\rReading {processed_pages}/{number_of_pages}")
            waiting = self._ser.in_waiting
            chunk = self._ser.read(waiting if waiting > 0 else 1).decode()
            if not chunk:
                continue
            # logger.debug(f"Received chunk: {chunk}")
            if 'o' in chunk or 'x' in chunk:
                processed_pages += 1
            if '#' in chunk:
                break
            self._text_buffer.append(chunk)
            if debug_limit is not None and processed_pages > debug_limit:
                break

        logger.debug('Finished to read memory layout!')
        final_buffer = "".join(self._text_buffer)
        streaks = "\n".join([line for line in final_buffer.split('\n') if '(' in line])
        logger.debug(f"Streaks = \n{streaks}")


    def read_memory_and_print(self):
        logger.debug(f"I hope this reads 256: {PACKET_SIZE}")
        self._in_buffer = bytearray()
        # serial_instance.write(b'B')
        # wait_for_a_text_on_serial(serial_instance=serial_instance, expected_text="MODE=UART_BIN", max_retries=100)
        # serial_instance.write(b'L')
        # wait_for_a_text_on_serial(serial_instance=serial_instance, expected_text="MEAS=48")
        def handle(page):
            logger.debug(f"Successfully read page:\n{page}")
        self._ser.write(b'R')
        wait_for_a_text_on_serial(serial_instance=self._ser, expected_text="READOUT")
        self._read_binary_and_do_something(handle)

    def _read_binary_and_do_something(self, do_something, max_size: int | None = None):
        current_size = 0
        while True:
            waiting = self._ser.in_waiting
            chunk = self._ser.read(waiting if waiting > 0 else 1)
            if not chunk:
                continue
            self._in_buffer.extend(chunk)
            while len(self._in_buffer) >= PACKET_SIZE:
                logger.debug(f"Current buffer length: {len(self._in_buffer)}")
                idx = self._in_buffer.find(MAGIC_BYTES)
                if idx == -1:
                    logger.debug("Dropping buffer all but last 3 bytes")
                    del self._in_buffer[:-3]
                    break

                if idx > 0:
                    logger.debug("Dropping buffer all up to where magic number was found ({idx})")
                    del self._in_buffer[:idx]
                    if len(self._in_buffer) < PACKET_SIZE:  # so we need to read more
                        break

                candidate = self._in_buffer[:PACKET_SIZE]

                # if self._verify_crc(candidate):
                #     # Valid packet! Remove it from buffer and return struct
                #     del self.buf[:PACKET_SIZE]
                page = FlashPage.from_buffer_copy(candidate)
                do_something(page)
                current_size += 1
                if max_size is not None and current_size >= max_size:
                    logger.debug(f"Reached max size({max_size})")
                    return
                # logger.debug(f"Successfully read page:\n{page}")
                # logger.debug(f"Dropping {PACKET_SIZE} from buffer after successful readout")
                del self._in_buffer[:PACKET_SIZE]
                # else:
                #     # Corrupted packet or false magic sync:
                #     # Drop ONLY the 4 magic bytes and keep scanning from byte 4
                #     del self.buf[:4]


if __name__ == '__main__':
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%H:%M:%S",
    )

    plogger.setLevel(logging.INFO)
    plogger.propagate = False
    p_handler = logging.StreamHandler()
    p_handler.terminator = ""
    plogger.addHandler(p_handler)

    ports = find_ports(vid = STM_VID, pid = STLINKv2_PID)
    
    if ports:
        logger.info("Found device(s):")
        for p in ports:
            logger.info(f"  Port: {p['port']}")
            logger.info(f"  Description: {p['description']}")
            logger.info(f"  VID:PID: {p['vid']:04X}:{p['pid']:04X}")
            logger.info(f"  Hardware ID: {p['hwid']}")
    else:
        logger.info("No devices found")
        exit(-1)

    # assume only one device:
    arduino_port = ports[0]["port"]
    baudrate = constants["SERIAL_BAUDRATE"]

    try:
        ser = serial.Serial(arduino_port, baudrate=baudrate, timeout=1)
        logger.info(f"Serial connection opened on {arduino_port} with baudrate {baudrate}")
        
        if ser.is_open:
            # for i in range(0, 10):
            #     rubbish = ser.readline()
            #     logger.debug(rubbish)
            #     if not rubbish:
            #         break
            # logger.info("Serial port is open and ready")
            # read_text(serial_instance=ser)
            sr = SerialReader(serial_instance=ser)
            sr.read_memory_layout(debug_limit=100)


        else:
            logger.info("Error: Serial port failed to open")
            exit(-2)

        logger.info("\nThat's all, folks!")
        
    except serial.SerialException as e:
        logger.info(f"Failed to open serial port {arduino_port}: {e}")
        exit(-2)
    except Exception as e:
        logger.info(f"Unexpected error during serial connection: {e}")
        exit(-3)
    finally:
        if 'ser' in locals():
            try:
                ser.close()
                logger.info("Serial connection closed")
            except Exception as e:
                logger.info(f"Error closing serial port: {e}")

