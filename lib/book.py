#!/usr/bin/env python3


class Book:
    """A class representing a book in the bookstore."""

    def __init__(self, title, page_count):
        """
        Initialize a Book instance.

        Args:
            title (str): The title of the book.
            page_count (int): The number of pages in the book.
        """
        self.title = title
        self.page_count = page_count

    @property
    def page_count(self):
        """Return the page count."""
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        """Validate that page_count is an integer before setting it."""
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        """Simulate turning a page of the book."""
        print("Flipping the page...wow, you read fast!")