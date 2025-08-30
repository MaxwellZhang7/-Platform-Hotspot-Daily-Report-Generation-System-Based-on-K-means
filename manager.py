import multiprocessing
import os
import json

# from checker import work
# from tasker.tasker import output_task, get_task_status
# from utils.util import print_info, time_str
from precess.main import result_docx
task_queue = multiprocessing.Queue()

has_init = False


def init():
    process = multiprocessing.Process(target=forever_run)
    process.start()


def init_task(x1,filename):
    global has_init
    if not has_init:
        has_init = True
        init()

    # task = {}
    # task["now_step"] = "waiting"
    # task["running_progress"] = 0
    # task["testing_progress"] = 0
    # task["test_result"] = {}
    # task["total_num"] = app.config["TOTAL_NUM"][which]
    # task["create_time"] = time_str()
    # task["env"] = env
    # task["which"] = which
    # output_task(uid, task)

    task_queue.put((x1,filename))

    return task_queue.qsize()


def forever_run():
    while True:
        x1,filename = task_queue.get()
        # task = get_task_status(uid, which)
        # task["now_step"] = "running"
        # output_task(uid, task)
        # print_info("Process %s begins to work %s" % (str(process_id), str(uid)))
        result_docx(x1,filename)
        # haikou_hot(x1,filename)
        # print_info("Process %s ends to work %s" % (str(process_id), str(uid)))
