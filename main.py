from util import get_input, test_and_plot
from my_logger import log
import math

# TODO - (INPUT) receive variable input - step 1
my_input = get_input()

log.info(f"Raw input received: {my_input}")

# TODO - (PROCESS) sanitize variable input - step 2
clean_input = []

for value in my_input:
    try:
        clean_input.append(float(value))
    except Exception as e:
        log.error(f"Invalid value {value}: {e}")
        exit()

a, b, c = clean_input

log.info(f"Sanitized input: a={a}, b={b}, c={c}")

# TODO - (PROCESS) control the logic for an edge case - step 3
if a == 0:
    log.error("Coefficient 'a' cannot be 0 for a quadratic equation.")
    print("Not a quadratic equation.")
    exit()

discriminant = (b ** 2) - (4 * a * c)

log.info(f"Discriminant calculated: {discriminant}")

# TODO - (PROCESS) control the logic for a normal case - step 4
roots = None

if discriminant < 0:
    log.warning("No real roots.")
    print("No real roots.")
    roots = None

elif discriminant == 0:
    root = (-b) / (2 * a)
    roots = (root,)
    print(f"Single root: {root}")

else:
    root1 = (-b + math.sqrt(discriminant)) / (2 * a)
    root2 = (-b - math.sqrt(discriminant)) / (2 * a)
    roots = (root1, root2)

    print(f"Root 1: {root1}")
    print(f"Root 2: {root2}")

# TODO - (OUTPUT) standardize output using logger - step 5
log.info(f"Computed roots: {roots}")

# TODO - (OUTPUT) test and plot graph - step 6
test_and_plot((a, b, c), roots)