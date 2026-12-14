import sys

#sanitizes floor inputs.  Only integers, g/G, b/B, and 'b#'/'B#' allowed
def elevatorSanitise(floor):
    
    if type(floor) is int:
        return floor
        
    if type(floor) is str:
        if(floor == 'G' or floor == 'g'):
            return 0
        if(floor == 'B' or floor == 'b'):
            return -1
        if floor.startswith(("b", "B")) and floor[1:].isdecimal():
            return -1*abs(int(floor[1:]))
        try:
            return int(floor)
        except ValueError:
            pass
    raise ValueError(
        f"Invalid floor {floor!r}. Pass a valid integer or a floor G, b/B, or b#/B#."
    )
    
#calculates startFloor time.
def elevatorTime(startFloor, l_traverseFloor):
    time=0
    l_floor = [startFloor, *l_traverseFloor]

    for i in range(len(l_floor) - 1):
        l_floor[i] = elevatorSanitise(l_floor[i])
        l_floor[i+1] = elevatorSanitise(l_floor[i+1])
        time += 10*abs(l_floor[i] - l_floor[i+1])
        
    return time, l_floor

if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) != 2 or not (
        args[0].startswith("start=") and args[1].startswith("floor=")
    ):
        sys.exit("Usage: python3 elevator.py start=12 floor=2,9,1,32")

    startFloor = args[0].split("=", 1)[1]
    l_stop = args[1].split("=", 1)[1].split(",")

    try:
        time, l_floor = elevatorTime(startFloor, l_stop)
    except ValueError as exc:
        sys.exit(str(exc))
    
    print( time, l_floor )
