"""datacloud-py-s3-multipart-calc — Calculates optimal AWS S3 / R2 multipart upload chunk size within 10,000-part limits."""
import math
def optimal_part_mb(total_gb, min_mb=8):
    raw_mb = math.ceil((total_gb * 1024) / 10000)
    return max(min_mb, raw_mb)
