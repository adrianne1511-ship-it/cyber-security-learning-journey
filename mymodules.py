
import datetime
import random


def create_time():
    return datetime.datetime.now()


def output_local_time(time_object):
    print("Local time:", time_object)


def calculate_difference(object1, object2):
    difference = object1 - object2
    return difference


def generate_random(maximum):
    return random.randint(0, maximum)
