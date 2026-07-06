import sys


def sum_powers(nums, index):
    if index >= len(nums):
        return 0

    value = nums[index]

    if value <= 0:
        return (value ** 4) + sum_powers(nums, index + 1)

    return sum_powers(nums, index + 1)


def process_cases(tokens, pos, remaining):
    if remaining == 0:
        return [], pos

    if pos >= len(tokens):
        return ["-1"], pos

    x = int(tokens[pos])
    pos += 1

    if pos >= len(tokens):
        result = "-1"
        outputs, new_pos = process_cases(tokens, pos, remaining - 1)
        return [result] + outputs, new_pos

    values = tokens[pos].split()
    pos += 1

    if len(values) != x:
        result = "-1"
    else:
        nums = list(map(int, values))
        result = str(sum_powers(nums, 0))

    outputs, new_pos = process_cases(tokens, pos, remaining - 1)
    return [result] + outputs, new_pos


def main():
    lines = sys.stdin.read().splitlines()

    if not lines:
        return

    n = int(lines[0])

    outputs, _ = process_cases(lines, 1, n)

    sys.stdout.write("\n".join(outputs))


if __name__ == "__main__":
    main()