
def main():
	first_set = set(map(int, input("Enter integers for the first set: ").split()))
	second_set = set(map(int, input("Enter integers for the second set: ").split()))

	print("Symmetric difference:", first_set.symmetric_difference(second_set))


if __name__ == "__main__":
	main()
