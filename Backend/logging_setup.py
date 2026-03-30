def setup_logger(logging):
    # Create logger
    logger = logging.getLogger("db_helper")

    # Set level
    logger.setLevel(logging.DEBUG)

    # Create file handler
    file_handler = logging.FileHandler("my_app.log")

    # Create formatter
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

    # Attach formatter to handler
    file_handler.setFormatter(formatter)
    #  attach handler to logger
    logger.addHandler(file_handler)
    return logger
