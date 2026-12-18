import argparse
import random
import sys


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()


def partition(array, left, right, rng):
    q = rng.randint(left, right)
    array[q], array[right] = array[right], array[q]
    pivot = array[right]
    i = left
    for j in range(left, right):
        if array[j] <= pivot:
            array[i], array[j] = array[j], array[i]
            i += 1
    array[i], array[right] = array[right], array[i]
    return i


def statistic(values, k, seed=None):
    if len(values) == 0:
        raise ValueError("пустой список")
    if type(k) != int:
        raise ValueError("k должно быть целым числом")
    if k < 1 or k > len(values):
        raise ValueError("k должно быть от 1 до длины массива")

    rng = random.Random(seed)
    target = k - 1
    left = 0
    right = len(values) - 1
    while left < right:
        p = partition(values, left, right, rng)
        if target == p:
            return values[p]
        if target < p:
            right = p - 1
        else:
            left = p + 1
    return values[left]


def check_places(places, count):
    if not 1 <= places <= count:
        raise ValueError(f"число мест должно быть от 1 до {count}")


def passing_score(values, places):
    work = []
    for value in values:
        work.append(value)
    rank = len(work) - places + 1
    return statistic(work, rank)


def select_participants(values, passing):
    result = []
    for i in range(len(values)):
        if values[i] >= passing:
            result.append(i)
    return result


def select_exact(values, passing, places):
    above = 0
    for value in values:
        if value > passing:
            above += 1
    free = places - above

    result = []
    for i in range(len(values)):
        if values[i] > passing:
            result.append(i)
        elif values[i] == passing and free > 0:
            result.append(i)
            free -= 1
    return result


def build_parser():
    parser = argparse.ArgumentParser()
    parser.add_argument("--values", type=int, nargs="+", required=True)
    parser.add_argument("--places", type=int, required=True)
    parser.add_argument("--exact", action="store_true")
    return parser


def main():
    args = build_parser().parse_args()
    check_places(args.places, len(args.values))
    passing = passing_score(args.values, args.places)
    print(passing)
    if args.exact:
        print_list(select_exact(args.values, passing, args.places))
    else:
        print_list(select_participants(args.values, passing))


if __name__ == "__main__":
    main()