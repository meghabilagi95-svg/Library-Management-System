import tkinter as tk
from tkinter import messagebox, ttk
from database import create_tables, add_book, add_member, retrieve_books, retrieve_members

class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.configure(bg="#ffcccc")  # Set background color to light red

        # Add heading label
        self.heading_label = tk.Label(root, text="Library Management System", font=("Helvetica", 18, "bold"), bg="#ffcccc")
        self.heading_label.pack(pady=(10, 20))  # Add some padding for aesthetics

        # Create tables if they don't exist
        create_tables()

        # Tab Control
        self.tab_control = ttk.Notebook(root)

        # Add Book Tab
        self.add_book_tab = tk.Frame(self.tab_control, bg="#ffcccc")
        self.tab_control.add(self.add_book_tab, text='Add Book')
        self.create_add_book_tab()
        

        # Add Member Tab
        self.add_member_tab = tk.Frame(self.tab_control, bg="#ffcccc")
        self.tab_control.add(self.add_member_tab, text='Add Member')
        self.create_add_member_tab()

        # Report Generation Tab
        self.report_generation_tab = tk.Frame(self.tab_control, bg="#ffcccc")
        self.tab_control.add(self.report_generation_tab, text='Generate Report')
        self.create_report_generation_tab()

        # Retrieve Books Tab
        self.retrieve_books_tab = tk.Frame(self.tab_control, bg="#ffcccc")
        self.tab_control.add(self.retrieve_books_tab, text='Retrieve Books')
        self.create_retrieve_books_tab()

        # Retrieve Members Tab
        self.retrieve_members_tab = tk.Frame(self.tab_control, bg="#ffcccc")
        self.tab_control.add(self.retrieve_members_tab, text='Retrieve Members')
        self.create_retrieve_members_tab()

        self.tab_control.pack(expand=1, fill='both', padx=10, pady=10)

        # Generate initial reports
        self.generate_report()

    def create_add_book_tab(self):
        """Create the Add Book tab."""
        self.book_title_label = tk.Label(self.add_book_tab, text="Title:", bg="#ffcccc")
        self.book_title_label.pack(pady=(10, 0))
        self.book_title_entry = tk.Entry(self.add_book_tab)
        self.book_title_entry.pack(pady=5)

        self.book_author_label = tk.Label(self.add_book_tab, text="Author:", bg="#ffcccc")
        self.book_author_label.pack(pady=(10, 0))
        self.book_author_entry = tk.Entry(self.add_book_tab)
        self.book_author_entry.pack(pady=5)

        self.book_price_label = tk.Label(self.add_book_tab, text="Price:", bg="#ffcccc")
        self.book_price_label.pack(pady=(10, 0))
        self.book_price_entry = tk.Entry(self.add_book_tab)
        self.book_price_entry.pack(pady=5)

        self.book_availability_label = tk.Label(self.add_book_tab, text="Availability:", bg="#ffcccc")
        self.book_availability_label.pack(pady=(10, 0))
        self.book_availability_entry = tk.Entry(self.add_book_tab)
        self.book_availability_entry.pack(pady=5)

        self.add_book_button = tk.Button(self.add_book_tab, text="Add Book", command=self.add_book, bg="red", fg="white")
        self.add_book_button.pack(pady=(10, 0))

    def create_add_member_tab(self):
        """Create the Add Member tab."""
        self.member_name_label = tk.Label(self.add_member_tab, text="Name:", bg="#ffcccc")
        self.member_name_label.pack(pady=(10, 0))
        self.member_name_entry = tk.Entry(self.add_member_tab)
        self.member_name_entry.pack(pady=5)

        self.member_type_label = tk.Label(self.add_member_tab, text="Membership Type:", bg="#ffcccc")
        self.member_type_label.pack(pady=(10, 0))
        self.member_type_entry = tk.Entry(self.add_member_tab)
        self.member_type_entry.pack(pady=5)

        self.member_expiry_label = tk.Label(self.add_member_tab, text="Expiry Date:", bg="#ffcccc")
        self.member_expiry_label.pack(pady=(10, 0))
        self.member_expiry_entry = tk.Entry(self.add_member_tab)
        self.member_expiry_entry.pack(pady=5)

        self.add_member_button = tk.Button(self.add_member_tab, text="Add Member", command=self.add_member, bg="red", fg="white")
        self.add_member_button.pack(pady=(10, 0))

    def create_report_generation_tab(self):
        """Create the Report Generation tab."""
        self.generate_report_button = tk.Button(self.report_generation_tab, text="Generate Report", command=self.generate_report, bg="red", fg="white")
        self.generate_report_button.pack(pady=(10, 0))

        # Frame for book report
        self.book_report_frame = tk.LabelFrame(self.report_generation_tab, text="Books Report", bg="#ffcccc")
        self.book_report_frame.pack(padx=10, pady=10, fill='both', expand=True)

        # Treeview for books report
        self.books_report_tree = ttk.Treeview(self.book_report_frame, columns=("ID", "Title", "Author", "Price", "Availability"), show='headings', height=10)
        self.books_report_tree.heading("ID", text="ID")
        self.books_report_tree.heading("Title", text="Title")
        self.books_report_tree.heading("Author", text="Author")
        self.books_report_tree.heading("Price", text="Price")
        self.books_report_tree.heading("Availability", text="Availability")
        self.books_report_tree.pack(padx=10, pady=10)

        # Frame for member report
        self.member_report_frame = tk.LabelFrame(self.report_generation_tab, text="Members Report", bg="#ffcccc")
        self.member_report_frame.pack(padx=10, pady=10, fill='both', expand=True)

        # Treeview for members report
        self.members_report_tree = ttk.Treeview(self.member_report_frame, columns=("ID", "Name", "Type", "Expiry"), show='headings', height=10)
        self.members_report_tree.heading("ID", text="ID")
        self.members_report_tree.heading("Name", text="Name")
        self.members_report_tree.heading("Type", text="Type")
        self.members_report_tree.heading("Expiry", text="Expiry")
        self.members_report_tree.pack(padx=10, pady=10)

    def create_retrieve_books_tab(self):
        """Create the Retrieve Books tab."""
        self.retrieve_books_button = tk.Button(self.retrieve_books_tab, text="Retrieve Books", command=self.retrieve_books, bg="red", fg="white")
        self.retrieve_books_button.pack(pady=(10, 0))

        # Treeview for displaying books
        self.books_tree = ttk.Treeview(self.retrieve_books_tab, columns=("ID", "Title", "Author", "Price", "Availability"), show='headings', height=10)
        self.books_tree.heading("ID", text="ID")
        self.books_tree.heading("Title", text="Title")
        self.books_tree.heading("Author", text="Author")
        self.books_tree.heading("Price", text="Price")
        self.books_tree.heading("Availability", text="Availability")
        self.books_tree.pack(padx=10, pady=10)

    def create_retrieve_members_tab(self):
        """Create the Retrieve Members tab."""
        self.retrieve_members_button = tk.Button(self.retrieve_members_tab, text="Retrieve Members", command=self.retrieve_members, bg="red", fg="white")
        self.retrieve_members_button.pack(pady=(10, 0))

        # Treeview for displaying members
        self.members_tree = ttk.Treeview(self.retrieve_members_tab, columns=("ID", "Name", "Type", "Expiry"), show='headings', height=10)
        self.members_tree.heading("ID", text="ID")
        self.members_tree.heading("Name", text="Name")
        self.members_tree.heading("Type", text="Type")
        self.members_tree.heading("Expiry", text="Expiry")
        self.members_tree.pack(padx=10, pady=10)

    def add_book(self):
        """Add a book using the inputs from the entry fields."""
        title = self.book_title_entry.get()
        author = self.book_author_entry.get()
        try:
            price = float(self.book_price_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid price.")
            return
        
        availability = self.book_availability_entry.get()
        add_book(title, author, price, availability)
        messagebox.showinfo("Success", "Book added successfully!")
        self.book_title_entry.delete(0, tk.END)
        self.book_author_entry.delete(0, tk.END)
        self.book_price_entry.delete(0, tk.END)
        self.book_availability_entry.delete(0, tk.END)

        # Automatically update reports
        self.generate_report()

    def add_member(self):
        """Add a member using the inputs from the entry fields."""
        name = self.member_name_entry.get()
        membership_type = self.member_type_entry.get()
        expiry_date = self.member_expiry_entry.get()
        add_member(name, membership_type, expiry_date)
        messagebox.showinfo("Success", "Member added successfully!")
        self.member_name_entry.delete(0, tk.END)
        self.member_type_entry.delete(0, tk.END)
        self.member_expiry_entry.delete(0, tk.END)

        # Automatically update reports
        self.generate_report()

    def generate_report(self):
        """Generate and display reports for books and members."""
        # Clear the current reports
        for row in self.books_report_tree.get_children():
            self.books_report_tree.delete(row)
        for row in self.members_report_tree.get_children():
            self.members_report_tree.delete(row)

        # Retrieve books and display in the report tree
        books = retrieve_books()
        for book in books:
            self.books_report_tree.insert('', 'end', values=book)

        # Retrieve members and display in the report tree
        members = retrieve_members()
        for member in members:
            self.members_report_tree.insert('', 'end', values=member)

    def retrieve_books(self):
        """Retrieve and display books in the treeview."""
        for row in self.books_tree.get_children():
            self.books_tree.delete(row)
        books = retrieve_books()
        for book in books:
            self.books_tree.insert('', 'end', values=book)

    def retrieve_members(self):
        """Retrieve and display members in the treeview."""
        for row in self.members_tree.get_children():
            self.members_tree.delete(row)
        members = retrieve_members()
        for member in members:
            self.members_tree.insert('', 'end', values=member)
            
    def delete_selected_book(self):
        """Delete the selected book from the database and update the view."""
        
        selected_item = self.books_tree.selection()
        
        if selected_item:
          book_id = self.books_tree.item(selected_item[0])['values'][0]
          delete_book(book_id)
          messagebox.showinfo("Success", "Book deleted successfully!")
          self.retrieve_books()  # Refresh the books list

def delete_selected_member(self):
    """Delete the selected member from the database and update the view."""
    selected_item = self.members_tree.selection()
    if selected_item:
        member_id = self.members_tree.item(selected_item[0])['values'][0]
        delete_member(member_id)
        messagebox.showinfo("Success", "Member deleted successfully!")
        self.retrieve_members()  # Refresh the members list
      

if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryApp(root)
    root.mainloop()
 