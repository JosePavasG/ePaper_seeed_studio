"""
Pin configuration for XIAO ePaper Display Board EE02.

SoC: ESP32-S3 Plus (ESP32-S3R8)
Display: 4.2" Monochrome ePaper 400x300 (SSD1683)
Connector: 24-pin FPC (set jumper to 24-Pin position)

Pin mapping based on XIAO ESP32-S3 Plus EE04 documentation
(same processor and pin routing as EE02).
"""

# --- SPI Bus (ePaper) ---
PIN_SPI_CLK = 7
PIN_SPI_MOSI = 9

# --- ePaper Control ---
PIN_EPD_CS = 44   # Chip Select (active low)
PIN_EPD_DC = 10   # Data/Command (low=command, high=data)
PIN_EPD_BUSY = 4  # Busy status (high while busy)
PIN_EPD_RST = 38  # Hardware reset (active low)

# --- User Buttons (active low) ---
PIN_BTN_REFRESH = 2   # KEY0
PIN_BTN_PREV = 3      # KEY1
PIN_BTN_NEXT = 5      # KEY2

# --- Battery Monitoring ---
PIN_BATT_VOLTAGE = 1  # ADC input for battery voltage
PIN_BATT_ADC_EN = 6   # Enable ADC reading (set high before reading)

# --- SPI Configuration ---
SPI_BAUDRATE = 4_000_000  # 4 MHz
SPI_BUS_ID = 1
