def stop_at_zero(n):
    if n == 0:
        return

    stop_at_zero(n-1)
stop_at_zero(10)