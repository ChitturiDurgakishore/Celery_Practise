from celery import shared_task
from time import sleep
from celery.result import AsyncResult
# Practising sleep
@shared_task
def add(x,y):
    sleep(10) 
    result=x+y
    print(f'The result is {result}')
    return result


@shared_task
def mul(x,y):
    result=x*y
    print(f'The result is {result}')
    return x*y