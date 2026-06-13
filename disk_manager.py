import math

def calculate_disk_blocks(size_bytes,block_size=4096):
    blocks = size_bytes // block_size

    if size_bytes % block_size != 0:
        blocks += 1

    return blocks