import logging
filename = "logs/app.log"
level = logging.INFO
format = "%(asctime)s - %(levelname)s - %(message)s"

logging.basicConfig(
    filename = filename,
    level = level,
    format= format

)