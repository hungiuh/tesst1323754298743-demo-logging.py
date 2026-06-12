import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(module)s - %(lineno)d - %(asctime)s: %(message)s",
    filename='text log.txt'
)

log = logging.getLogger(__name__)


def divide(first_num:float, second_num:float)->float:
    logging.info(f'Số thứ nhất là: {first_num}')
    logging.info(f'Số thứ nhất là: {second_num}')
    result = first_num/second_num
    return result

result = divide(10,5)
logging.debug(f'Gía trị là: {result}')