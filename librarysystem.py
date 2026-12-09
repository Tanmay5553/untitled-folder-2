class Book:
	def __init__(self, title, author):
		self.title = title
		self.author = author
		self.is_borrowed = False

	def borrow(self):
		if self.is_borrowed:
			print(f'"{self.title}" is already borrowed.')
			return False
		self.is_borrowed = True
		print(f'You borrowed "{self.title}".')
		return True

	def return_book(self):
		if not self.is_borrowed:
			print(f'"{self.title}" was not borrowed.')
			return False
		self.is_borrowed = False
		print(f'You returned "{self.title}".')
		return True

	def __str__(self):
		status = "Borrowed" if self.is_borrowed else "Available"
		return f"{self.title} by {self.author} ({status})"


if __name__ == "__main__":
	book1 = Book("The Hobbit", "J.R.R. Tolkien")
	book2 = Book("Pride and Prejudice", "Jane Austen")

	print(book1)
	print(book2)

	book1.borrow()
	print(book1)
	book1.return_book()
	print(book1)
