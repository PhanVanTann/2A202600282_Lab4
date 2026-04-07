import logging
import os

def setup_logger(name="travelbuddy", log_file="app.log"):
    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # format log
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
    )

    # ghi file
    file_handler = logging.FileHandler(f"logs/{log_file}")
    file_handler.setFormatter(formatter)

    # log ra console
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger