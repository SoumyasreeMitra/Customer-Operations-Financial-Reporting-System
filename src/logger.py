import logging
import os
from datetime import datetime
from config import LOG_DIR

def setup_logger():
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)

    log_file = os.path.join(
        LOG_DIR,
        f"report_log_{datetime.now().strftime('%Y_%m_%d')}.log"
    )

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    return logging