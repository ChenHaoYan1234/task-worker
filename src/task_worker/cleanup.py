import atexit

from .defines import Status
from .setting import getGlobalSetting


@atexit.register
def cleanup():
    '''Clean up function to be called when the program exits'''
    gs = getGlobalSetting()
    # Iterate through the worker table and close any open connections
    for key, value in list(gs.worker_table.items()):
        if gs.worker_table[key].status != Status.CLOSED:
            gs.worker_table[key].close()
        # Unregister the connection from the global setting
        gs.unregister(value)
    # Iterate through the pool table and close any open connections
    for key, value in list(gs.pool_table.items()):
        if not gs.pool_table[key]['pool'].closed:
            gs.pool_table[key]['pool'].close()
        # Unregister the connection from the global setting
        gs.unregister(value['pool'])
