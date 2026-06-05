from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk  # pip install pillow
import random, os
from tkinter import messagebox
import tempfile
from time import strftime
import sqlite3
import datetime

# SQLite Connection
conn = sqlite3.connect("swipecart.db")  # This will create a new database file if not exists
cursor = conn.cursor()

# Create table to store bill history
cursor.execute("""
CREATE TABLE IF NOT EXISTS bills (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    items TEXT,
    total REAL
)
""")
conn.commit()
# ─── ADD VERIFICATION HERE ───────────────────
cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table' AND name='bills';"
)
result = cursor.fetchone()
if result:
    print("✅ Table 'bills' exists.")
else:
    print("❌ Table 'bills' does NOT exist.")
    
# Save function
def save_bill_to_db(items, total):
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("INSERT INTO bills (date, items, total) VALUES (?, ?, ?)", (date, items, total))
    conn.commit()

class Login:
    def __init__(self, root):
        self.root = root
        self.root.geometry("400x300+500+200")
        self.root.title("Login - SwipeCart")
        self.root.configure(bg="white")

        Label(root, text="Username", bg="white", font=("Arial", 12)).pack(pady=10)
        self.username = Entry(root, font=("Arial", 12))
        self.username.pack()

        Label(root, text="Password", bg="white", font=("Arial", 12)).pack(pady=10)
        self.password = Entry(root, show='*', font=("Arial", 12))
        self.password.pack()

        Button(root, text="Login", command=self.login, font=("Arial", 12), bg="#4CAF50", fg="white").pack(pady=20)

    def login(self):
        user = self.username.get()
        pwd = self.password.get()

        if user == "arnisha" and pwd == "arnisha18":  # You can change this or fetch from DB
            messagebox.showinfo("Login Successful", "Welcome to SwipeCart!")
            self.root.destroy()  # Close login window
            open_main_app()      # Open billing app
        else:
            messagebox.showerror("Error", "Invalid username or password!")


def open_main_app():
    from tkinter import Tk, Label  # ensure Tk is in scope
    root2 = Tk()
    root2.title("SwipeCart Billing System")
    root2.geometry("800x600")
    Label(root2, text="Welcome to SwipeCart!", font=("Arial", 18)).pack(pady=20)
    # Later: instantiate your Bill_App here, e.g.:
    app = Bill_App(root2)
    root2.mainloop()


class Bill_App:
   def __init__(self, root):
        self.root = root
        self.root.geometry("1530x800+0+0")
        self.root.title("Billing Software")


        # === Database Connection ===
        self.conn = sqlite3.connect("swipecart.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS bills (
                bill_no TEXT,
                customer_name TEXT,
                phone TEXT,
                email TEXT,
                products TEXT,
                subtotal REAL,
                tax REAL,
                total REAL
            )
        ''')
        self.conn.commit()


        # Variables
        self.c_name=StringVar()
        self.c_phon=StringVar()
        self.bill_no=StringVar()
        z=random.randint(1000,9999)
        self.bill_no.set(z)
        self.c_email=StringVar()
        self.search_bill=StringVar()
        self.product=StringVar()
        self.prices=IntVar()
        self.qty=IntVar()
        self.sub_total=StringVar()
        self.tax_input=StringVar()
        self.total=StringVar()


        # Product Categories List
        self.Category = ["Select Option", "Vegetables", "Fruits", "Dairy Products", "Household Essentials", "Snacks", "Drinks"]

        # Sub Category Vegetables
        self.SubCatVegetables = ["Leafy", "Root", "Nightshade", "Allium", "Tuber"]

        self.Leafy = ["Spinach", "Coriander", "Methi"]
        self.price_spinach = 30
        self.price_coriander = 15
        self.price_methi = 20

        self.Root = ["Carrot", "Beetroot", "Radish"]
        self.price_carrot = 40
        self.price_beetroot = 35
        self.price_radish = 25

        self.Nightshade = ["Brinjal", "Tomato", "Capsicum"]
        self.price_brinjal = 45
        self.price_tomato = 30
        self.price_capsicum = 50

        self.Allium = ["Onion", "Garlic", "Spring Onion"]
        self.price_onion = 25
        self.price_garlic = 40
        self.price_springonion = 35

        self.Tuber = ["Potato", "Sweet Potato", "Yam"]
        self.price_potato = 20
        self.price_sweetpotato = 30
        self.price_yam = 40

        # Sub Category Fruits
        self.SubCatFruits = ["Citrus", "Berries", "Tropical", "Pome", "Melons"]

        self.Citrus = ["Orange", "Lemon", "Mosambi"]
        self.price_orange = 60
        self.price_lemon = 50
        self.price_mosambi = 55

        self.Berries = ["Strawberry", "Blueberry", "Raspberry"]
        self.price_strawberry = 120
        self.price_blueberry = 180
        self.price_raspberry = 160

        self.Tropical = ["Mango", "Banana", "Papaya"]
        self.price_mango = 100
        self.price_banana = 40
        self.price_papaya = 50

        self.Pome = ["Apple", "Pear", "Pomegranate"]
        self.price_apple = 80
        self.price_pear = 70
        self.price_pomegranate = 90

        self.Melons = ["Watermelon", "Muskmelon", "Cantaloupe"]
        self.price_watermelon = 60
        self.price_muskmelon = 65
        self.price_cantaloupe = 70

        # Sub Category Dairy Products
        self.SubCatDairy = ["Milk", "Curd", "Cheese", "Butter", "Paneer"]

        self.Milk = ["Toned Milk", "Full Cream", "Flavored Milk"]
        self.price_tonedmilk = 30
        self.price_fullcream = 35
        self.price_flavoredmilk = 40

        self.Curd = ["Plain Curd", "Greek Yogurt", "Flavored Yogurt"]
        self.price_plaincurd = 25
        self.price_greekyogurt = 45
        self.price_flavoredyogurt = 50

        self.Cheese = ["Cheddar", "Mozzarella", "Processed"]
        self.price_cheddar = 90
        self.price_mozzarella = 100
        self.price_processed = 85

        self.Butter = ["Salted", "Unsalted", "Garlic Butter"]
        self.price_salted = 50
        self.price_unsalted = 55
        self.price_garlicbutter = 60

        self.Paneer = ["Fresh Paneer", "Malai Paneer", "Tofu"]
        self.price_freshpaneer = 80
        self.price_malaipaneer = 85
        self.price_tofu = 70


        # Sub Category Household Essentials
        self.SubCatHousehold = ["Cleaning", "Personal Care", "Laundry", "Kitchen", "Toiletries"]

        self.Cleaning = ["Floor Cleaner", "Toilet Cleaner", "Glass Cleaner"]
        self.price_floorcleaner = 120
        self.price_toiletcleaner = 100
        self.price_glasscleaner = 110

        self.PersonalCare = ["Soap", "Shampoo", "Face Wash"]
        self.price_soap = 35
        self.price_shampoo = 150
        self.price_facewash = 140

        self.Laundry = ["Detergent Powder", "Liquid Detergent", "Fabric Softener"]
        self.price_detergentpowder = 90
        self.price_liquiddetergent = 110
        self.price_fabricsoftener = 95

        self.Kitchen = ["Dishwash Liquid", "Scrub Pad", "Aluminum Foil"]
        self.price_dishwashliquid = 45
        self.price_scrubpad = 25
        self.price_aluminumfoil = 60

        self.Toiletries = ["Toilet Paper", "Handwash", "Tissue Box"]
        self.price_toiletpaper = 30
        self.price_handwash = 60
        self.price_tissuebox = 50


        # Sub Category Snacks
        self.SubCatSnacks = ["Chips", "Biscuits", "Namkeen", "Chocolates", "Noodles"]

        self.Chips = ["Lays", "Pringles", "Kurkure"]
        self.price_lays = 20
        self.price_pringles = 80
        self.price_kurkure = 25

        self.Biscuits = ["Parle-G", "Oreo", "Bourbon"]
        self.price_parleg = 10
        self.price_oreo = 30
        self.price_bourbon = 25

        self.Namkeen = ["Aloo Bhujia", "Moong Dal", "Chana Dal"]
        self.price_aloobhujia = 40
        self.price_moongdal = 35
        self.price_chanadal = 30

        self.Chocolates = ["Dairy Milk", "KitKat", "5 Star"]
        self.price_dairymilk = 40
        self.price_kitkat = 20
        self.price_fivestar = 25

        self.Noodles = ["Maggi", "Yippee", "Top Ramen"]
        self.price_maggi = 15
        self.price_yippee = 20
        self.price_topramen = 18



        # Sub Category Drinks
        self.SubCatDrinks = ["Soft Drinks", "Juices", "Energy Drinks", "Flavored Water", "Milk-Based"]

        self.SoftDrinks = ["Coca-Cola", "Pepsi", "Sprite"]
        self.price_cocacola = 40
        self.price_pepsi = 40
        self.price_sprite = 40

        self.Juices = ["Mango Juice", "Orange Juice", "Mixed Fruit Juice"]
        self.price_mangojuice = 30
        self.price_orangejuice = 30
        self.price_mixedfruitjuice = 35

        self.EnergyDrinks = ["Red Bull", "Monster", "Glucon-D"]
        self.price_redbull = 120
        self.price_monster = 140
        self.price_glucond = 30

        self.FlavoredWater = ["Lemon Water", "Mint Water", "Cucumber Water"]
        self.price_lemonwater = 25
        self.price_mintwater = 25
        self.price_cucumberwater = 30

        self.MilkBased = ["Chocolate Milk", "Badam Milk", "Rose Milk"]
        self.price_chocolatemilk = 35
        self.price_badammilk = 40
        self.price_rosemilk = 38


        # Image 1
        img_1 = Image.open("image/a.jpg")
        img_1 = img_1.resize((765, 130), Image.Resampling.LANCZOS)
        self.photoimg_1 = ImageTk.PhotoImage(img_1)

        lbl_img_1 = Label(self.root, image=self.photoimg_1)
        lbl_img_1.place(x=0, y=0, width=765, height=130)

        # Image 2
        img_2 = Image.open("image/c.jpg")
        img_2 = img_2.resize((765, 130), Image.Resampling.LANCZOS)
        self.photoimg_2 = ImageTk.PhotoImage(img_2)

        lbl_img_2 = Label(self.root, image=self.photoimg_2)
        lbl_img_2.place(x=765, y=0, width=765, height=130)

        # Title
        lbl_title = Label(self.root, text="SwipeCart: Grocery Billing Tool",font=("times new roman", 35, "bold"), bg="white", fg="maroon")
        lbl_title.place(x=0, y=130, width=1530, height=45)

        # Time
        def time():
            string = strftime('%H:%M:%S %p')
            lbl.config(text = string)
            lbl.after(1000, time)

        lbl = Label(lbl_title, font = ('times new roman', 16, 'bold'),background = 'white',foreground = 'black')
        lbl.place(x=0,y=(0),width=120,height=45)
        time()

        # Main Frame
        Main_Frame = Frame(self.root, bd=5, relief=GROOVE, bg="white")
        Main_Frame.place(x=0, y=175, width=1530, height=620)

        # Customer Label Frame
        Cust_Frame = LabelFrame(Main_Frame, text="Customer", font=("times new roman", 12, "bold"),bg="white", fg="red")
        Cust_Frame.place(x=10, y=5, width=350, height=140)

        self.lbl_mob = Label(Cust_Frame, text="Mobile No", font=("times new roman", 12, "bold"), bg="white")
        self.lbl_mob.grid(row=0, column=0, sticky=W, padx=5, pady=2)

        self.entry_mob = ttk.Entry(Cust_Frame,textvariable=self.c_phon, font=("times new roman", 12, "bold"), width=24)
        self.entry_mob.grid(row=0, column=1, sticky=W, padx=5, pady=2)

        self.lblCustName = Label(Cust_Frame, text="Customer Name", font=("arial", 10, "bold"), bg="white")
        self.lblCustName.grid(row=1, column=0, sticky=W, padx=5, pady=2)

        self.txtCustName = ttk.Entry(Cust_Frame,textvariable=self.c_name, font=("arial", 10, "bold"), width=24)
        self.txtCustName.grid(row=1, column=1, sticky=W, padx=5, pady=2)

        self.lblEmail = Label(Cust_Frame, text="Email", font=("arial", 12, "bold"), bg="white")
        self.lblEmail.grid(row=2, column=0, sticky=W, padx=5, pady=2)

        self.txtEmail = ttk.Entry(Cust_Frame,textvariable=self.c_email, font=("arial", 12, "bold"), width=24)
        self.txtEmail.grid(row=2, column=1, sticky=W, padx=5, pady=2)

        # Product Label Frame
        Product_Frame = LabelFrame(Main_Frame, text="Product", font=("arial", 12, "bold"), bg="white", fg="red")
        Product_Frame.place(x=370, y=5, width=620, height=140)

        #Category
        self.lblCategory = Label(Product_Frame, text="Select Categories", font=("arial", 12, "bold"), bg="white", bd=4)
        self.lblCategory.grid(row=0, column=0, sticky=W, padx=5, pady=2)

        self.Combo_Category = ttk.Combobox(Product_Frame,value=self.Category, font=("arial", 10, "bold"), width=24, state="readonly")
        self.Combo_Category.current(0)
        self.Combo_Category.grid(row=0, column=1, sticky=W, padx=5, pady=2)
        self.Combo_Category.bind("<<ComboboxSelected>>",self.Categories)
 
        
        #Sub Category
        self.lblSubCategory = Label(Product_Frame, text="Subcategory", font=("arial", 12, "bold"), bg="white", bd=4)
        self.lblSubCategory.grid(row=1, column=0, sticky=W, padx=5, pady=2)

        self.ComboSubCategory = ttk.Combobox(Product_Frame,value=[""], font=("arial", 10, "bold"), width=24, state="readonly")
        self.ComboSubCategory.grid(row=1, column=1, padx=5, pady=2)
        self.ComboSubCategory.bind("<<ComboboxSelected>>",self.Product_add)


        #Product
        self.lblproduct = Label(Product_Frame, text="Product Name", font=("arial", 12, "bold"), bg="white", bd=4)
        self.lblproduct.grid(row=2, column=0, sticky=W, padx=5, pady=2)

        self.ComboProduct = ttk.Combobox(Product_Frame,textvariable=self.product, font=("arial", 10, "bold"), width=24, state="readonly")
        self.ComboProduct.grid(row=2, column=1, padx=5, pady=2)
        self.ComboProduct.bind("<<ComboboxSelected>>",self.price)


        #Price
        self.lblPrice = Label(Product_Frame, text="Price", font=("arial", 12, "bold"), bg="white", bd=4)
        self.lblPrice.grid(row=0, column=2, sticky=W, padx=5, pady=2)

        self.ComboPrice = ttk.Combobox(Product_Frame,textvariable=self.prices, font=("arial", 10, "bold"), width=24, state="readonly")
        self.ComboPrice.grid(row=0, column=3, sticky=W, padx=5, pady=2)
        


        #Quantity
        self.lblQty = Label(Product_Frame, text="Qty", font=("arial", 12, "bold"), bg="white", bd=4)
        self.lblQty.grid(row=1, column=2, sticky=W, padx=5, pady=2)

        self.ComboQty = ttk.Entry(Product_Frame,textvariable=self.qty, font=("arial", 10, "bold"), width=24)
        self.ComboQty.grid(row=1, column=3, padx=5, pady=2)

        # Middle Frame
        MiddleFrame = Frame(Main_Frame, bd=10)
        MiddleFrame.place(x=10, y=150, width=980, height=340)

        # Image 3
        img_3 = Image.open("image/b.jpg")
        img_3 = img_3.resize((490, 340), Image.Resampling.LANCZOS)
        self.photoimg_3 = ImageTk.PhotoImage(img_3)

        lbl_img_3 = Label(MiddleFrame, image=self.photoimg_3)
        lbl_img_3.place(x=0, y=0, width=489, height=340)

        # Image 4
        img_4 = Image.open("image/d.jpg")
        img_4 = img_4.resize((490, 340), Image.Resampling.LANCZOS)
        self.photoimg_4 = ImageTk.PhotoImage(img_4)

        lbl_img_4 = Label(MiddleFrame, image=self.photoimg_4)
        lbl_img_4.place(x=491, y=0, width=490, height=340)

        # Search
        Search_Frame = Frame(Main_Frame, bd=2, bg="white")
        Search_Frame.place(x=1020, y=15, width=500, height=40)

        self.lblBill = Label(Search_Frame, font=('arial', 12, 'bold'), fg="white", bg="red", text="Bill Number")
        self.lblBill.grid(row=0, column=0, sticky=W, padx=1)

        self.txt_Entry_Search = ttk.Entry(Search_Frame,textvariable=self.search_bill, font=('arial', 10, 'bold'), width=24)
        self.txt_Entry_Search.grid(row=0, column=1, sticky=W, padx=2)

        self.BtnSearch = Button(Search_Frame,command=self.find_bill, text="Search", font=('arial', 10, 'bold'), bg="brown", fg="white", width=15, cursor="hand2")
        self.BtnSearch.grid(row=0, column=2)

        # Bill Area
        RightLabelFrame = LabelFrame(Main_Frame, text="Bill Area", font=("times new roman", 12, "bold"), bg="white", fg="red")
        RightLabelFrame.place(x=1000, y=45, width=480, height=440)

        scroll_y = Scrollbar(RightLabelFrame, orient=VERTICAL)
        self.textarea = Text(RightLabelFrame, yscrollcommand=scroll_y.set, bg="white", fg="black", font=("times new roman", 12, "bold"))
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_y.config(command=self.textarea.yview)
        self.textarea.pack(fill=BOTH, expand=1)

        # Bill Counter Bottom Frame
        Bottom_Frame = LabelFrame(Main_Frame, text="Bill Counter", font=("arial", 12, "bold"), bg="white", fg="red")
        Bottom_Frame.place(x=0, y=485, width=1520, height=125)

        self.lblSubTotal = Label(Bottom_Frame, font=('arial', 12, 'bold'), bg="white", text="Sub Total", bd=4)
        self.lblSubTotal.grid(row=0, column=0, sticky=W, padx=5, pady=2)

        self.EntySubTotal = ttk.Entry(Bottom_Frame,textvariable=self.sub_total, font=('arial', 10, 'bold'), width=26)
        self.EntySubTotal.grid(row=0, column=1, sticky=W, padx=5, pady=2)

        self.lbl_tax = Label(Bottom_Frame, font=('arial', 12, 'bold'), bg="white", text="Govt. Tax", bd=4)
        self.lbl_tax.grid(row=1, column=0, sticky=W, padx=5, pady=2)

        self.txt_tax = ttk.Entry(Bottom_Frame,textvariable=self.tax_input, font=('arial', 10, 'bold'), width=24)
        self.txt_tax.grid(row=1, column=1, sticky=W, padx=5, pady=2)

        self.lblAmountTotal = Label(Bottom_Frame, font=('arial', 12, 'bold'), bg="white", text="Total", bd=4)
        self.lblAmountTotal.grid(row=2, column=0, sticky=W, padx=5, pady=2)

        self.txtAmountTotal = ttk.Entry(Bottom_Frame,textvariable=self.total, font=('arial', 10, 'bold'), width=24)
        self.txtAmountTotal.grid(row=2, column=1, sticky=W, padx=5, pady=2)

        # Button Frame
        Btn_Frame = Frame(Bottom_Frame, bd=2, bg="white")
        Btn_Frame.place(x=320, y=0)

        self.BtnAddToCart = Button(Btn_Frame,command=self.AddItem, height=2, text="Add To Cart", font=('arial', 15, 'bold'), bg="brown", fg="white", width=10, cursor="hand2")
        self.BtnAddToCart.grid(row=0, column=0)

        self.Btngenerate_bill = Button(Btn_Frame,command=self.gen_bill, height=2, text="Generate Bill", font=('arial', 15, 'bold'), bg="brown", fg="white", width=10, cursor="hand2")
        self.Btngenerate_bill.grid(row=0, column=1)

        self.BtnSave = Button(Btn_Frame,command=self.save_bill, height=2, text="Save Bill", font=('arial', 15, 'bold'), bg="brown", fg="white", width=10, cursor="hand2")
        self.BtnSave.grid(row=0, column=2)

        self.BtnPrint = Button(Btn_Frame,command=self.iprint, height=2, text="Print", font=('arial', 15, 'bold'), bg="brown", fg="white", width=10, cursor="hand2")
        self.BtnPrint.grid(row=0, column=3)

        self.BtnClear = Button(Btn_Frame,command=self.clear, height=2, text="Clear", font=('arial', 15, 'bold'), bg="brown", fg="white", width=10, cursor="hand2")
        self.BtnClear.grid(row=0, column=4)

        self.BtnExit = Button(Btn_Frame,command=self.root.destroy, height=2, text="Exit", font=('arial', 15, 'bold'), bg="brown", fg="white", width=10, cursor="hand2")
        self.BtnExit.grid(row=0, column=5)

        self.BtnView = Button(Btn_Frame,command=self.view_bills, height=2, text="View Bills", font=('arial', 15, 'bold'), bg="brown", fg="white", width=10, cursor="hand2")
        self.BtnView.grid(row=0, column=6)

        self.BtnDelete = Button(Btn_Frame,command=self.delete_bill, height=2, text="Delete Bill", font=('arial', 15, 'bold'), bg="brown", fg="white", width=10, cursor="hand2")
        self.BtnDelete.grid(row=0, column=7)

        self.BtnExport = Button(Btn_Frame,command=self.export_to_csv, height=2, text="Export CSV", font=('arial', 15, 'bold'), bg="brown", fg="white", width=10, cursor="hand2")
        self.BtnExport.grid(row=0, column=8)



        self.welcome()

        self.l=[]



    #=======================Function declaration=============================

   def welcome(self):
       self.textarea.delete(1.0,END)
       self.textarea.insert(END,"\t\t    GreenGrove Mart")
       self.textarea.insert(END,f"\n Bill Number : {self.bill_no.get()}")
       self.textarea.insert(END,f"\n Customer Name: {self.c_name.get()}")
       self.textarea.insert(END,f"\n Phone Number : {self.c_phon.get()}")
       self.textarea.insert(END,f"\n Customer Email : {self.c_email.get()}")

       self.textarea.insert(END,"\n ================================================")
       self.textarea.insert(END,f"\n Products\t\tQTY\t\tPrice")
       self.textarea.insert(END,"\n ================================================\n")




   def AddItem(self):
        Tax = 5 

        self.n = self.prices.get()
        self.m = self.qty.get() * self.n
        self.l.append(self.m)

        if self.product.get() == "":
            messagebox.showerror("Error", "Please select the product name")
        else:
            self.textarea.insert(END, f"\n {self.product.get()}\t\t{self.qty.get()}\t\t{self.m:.2f}")

            subtotal = sum(self.l)
            tax_amount = (subtotal * Tax) / 100
            total_amount = subtotal + tax_amount

            self.sub_total.set(f"Rs.{subtotal:.2f}")
            self.tax_input.set(f"Rs.{tax_amount:.2f}")
            self.total.set(f"Rs.{total_amount:.2f}")


   def gen_bill(self):
       if self.product.get()=="":
           messagebox.showerror("Error","Please Add a Product to Cart")
       else:
           text=self.textarea.get(10.0,(10.0+float(len(self.l))))
           self.welcome()
           self.textarea.insert(END,text)
           self.textarea.insert(END,"\n ================================================")
           self.textarea.insert(END,f"\n Sub Amount:\t\t\t\t{self.sub_total.get()}")
           self.textarea.insert(END,f"\n Tax Amount:\t\t\t\t{self.tax_input.get()}")
           self.textarea.insert(END,f"\n Total Amount:\t\t\t\t{self.total.get()}")
           self.textarea.insert(END,"\n ================================================")


         # Prepare bill data
       items_string = self.textarea.get("1.0", "end-1c")
       total_price = float(self.total.get())

       # Save to DB
       save_bill_to_db(items_string, total_price)


  
   def save_bill(self):
        op = messagebox.askyesno("Save Bill", "Do you want to save the Bill?")
        if op > 0:
            self.bill_data = self.textarea.get(1.0, END)
            with open('bills/' + str(self.bill_no.get()) + ".txt", 'w') as f1:
                f1.write(self.bill_data)
            try:
                self.cursor.execute('''
                    INSERT INTO bills (bill_no, customer_name, phone, email, products, subtotal, tax, total)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    self.bill_no.get(), self.c_name.get(), self.c_phon.get(), self.c_email.get(),
                    self.textarea.get("10.0", "end-1c"),
                    float(self.sub_total.get().replace("Rs.", "")),
                    float(self.tax_input.get().replace("Rs.", "")),
                    float(self.total.get().replace("Rs.", ""))
                ))
                self.conn.commit()
                messagebox.showinfo("Saved", f"Bill No: {self.bill_no.get()} saved to database.")
            except Exception as e:
                messagebox.showerror("DB Error", f"Error saving to DB: {e}")


   def delete_bill(self):
        bill_no = self.search_bill.get().strip()
        if not bill_no:
            messagebox.showerror("Error", "Enter a Bill Number to delete")
            return
        try:
            self.cursor.execute("DELETE FROM bills WHERE bill_no = ?", (bill_no,))
            self.conn.commit()
            messagebox.showinfo("Deleted", f"Bill No {bill_no} deleted successfully")
        except Exception as e:
            messagebox.showerror("DB Error", f"Error deleting bill: {e}")


   def export_to_csv(self):
        try:
            self.cursor.execute("SELECT * FROM bills")
            rows = self.cursor.fetchall()
            if not rows:
                messagebox.showinfo("Export", "No bills to export.")
                return
            with open("all_bills.csv", "w", newline="") as f:
                import csv
                writer = csv.writer(f)
                writer.writerow(["Bill No", "Customer Name", "Phone", "Email", "Products", "Subtotal", "Tax", "Total"])
                writer.writerows(rows)
            messagebox.showinfo("Exported", "All bills exported to all_bills.csv")
        except Exception as e:
            messagebox.showerror("Export Error", f"Could not export bills: {e}")




   def iprint(self):
       q=self.textarea.get(1.0,"end-1c")
       filename=tempfile.mktemp('.txt')
       open(filename,'w').write(q)
       os.startfile(filename,"print")



   def find_bill(self):
        bill_no = self.search_bill.get().strip()  # Get the bill number from the user input
        if not bill_no:  # If no bill number is provided
            messagebox.showerror("Error", "Please enter a Bill Number to search.")
            return

        try:
            # Query the database for the bill number
            self.cursor.execute(
                "SELECT customer_name, phone, email, products, subtotal, tax, total "
                "FROM bills WHERE bill_no = ?", (bill_no,)
            )
            row = self.cursor.fetchone()  # Fetch the first matching row
            if not row:  # If no result is found
                messagebox.showerror("Error", f"No record found for Bill No: {bill_no}")
                return

            # Extract details from the result
            cust_name, phone, email, products, subtotal, tax, total = row

            # Populate the fields with the retrieved information
            self.c_name.set(cust_name)
            self.c_phon.set(phone)
            self.c_email.set(email)
            self.sub_total.set(f"{subtotal:.2f}")
            self.tax_input.set(f"{tax:.2f}")
            self.total.set(f"{total:.2f}")

            # Show the bill details in the text area
            self.textarea.delete(1.0, END)  # Clear any existing text
            self.textarea.insert(END, f"\t\t    GreenGrove Mart\n")
            self.textarea.insert(END, f" Bill Number : {bill_no}\n")
            self.textarea.insert(END, f" Customer Name: {cust_name}\n")
            self.textarea.insert(END, f" Phone Number : {phone}\n")
            self.textarea.insert(END, f" Customer Email: {email}\n")
            self.textarea.insert(END, "================================================\n")
            self.textarea.insert(END, f"{products}\n")
            self.textarea.insert(END, "================================================\n")
            self.textarea.insert(END, f" Sub Amount:\t{subtotal:.2f}\n")
            self.textarea.insert(END, f" Tax Amount:\t{tax:.2f}\n")
            self.textarea.insert(END, f" Total Amount:\t{total:.2f}\n")
            self.textarea.insert(END, "================================================\n")

        except Exception as e:
            messagebox.showerror("Database Error", f"Failed to fetch bill: {e}")




   def clear(self):
       self.textarea.delete(1.0,END)
       self.c_name.set("")
       self.c_phon.set("")
       self.c_email.set("")
       x=random.randint(1000,9999)
       self.bill_no.set(str(x))
       self.search_bill.set("")
       self.product.set("")
       self.prices.set(0)
       self.l=[0]
       self.qty.set(0)
       self.total.set("")
       self.sub_total.set("")
       self.tax_input.set('')
       self.welcome()


   def view_bills(self):
        try:
            self.cursor.execute("SELECT * FROM bills")
            rows = self.cursor.fetchall()
            if not rows:
                messagebox.showinfo("No Bills", "There are no saved bills.")
                return

            # Build a single string to dump into the textarea
            header = "BillNo\tCustomer\tPhone\tEmail\tProducts\tSub\tTax\tTotal\n" + "="*80 + "\n"
            body   = "\n".join("\t".join(str(col) for col in row) for row in rows)

            self.textarea.delete(1.0, END)
            self.textarea.insert(END, header + body)

        except Exception as e:
            messagebox.showerror("DB Error", f"Could not load bills: {e}")


   
               

   def Categories(self,event=""):
        if self.Combo_Category.get() == "Vegetables":
           self.ComboSubCategory.config(value=self.SubCatVegetables)
           self.ComboSubCategory.current(0)

        if self.Combo_Category.get() == "Fruits":
            self.ComboSubCategory.config(value=self.SubCatFruits)
            self.ComboSubCategory.current(0)

        elif self.Combo_Category.get() == "Dairy Products":
            self.ComboSubCategory.config(value=self.SubCatDairy)
            self.ComboSubCategory.current(0)

        elif self.Combo_Category.get() == "Household Essentials":
            self.ComboSubCategory.config(value=self.SubCatHousehold)
            self.ComboSubCategory.current(0)

        elif self.Combo_Category.get() == "Snacks":
            self.ComboSubCategory.config(value=self.SubCatSnacks)
            self.ComboSubCategory.current(0)

        elif self.Combo_Category.get() == "Drinks":
            self.ComboSubCategory.config(value=self.SubCatDrinks)
            self.ComboSubCategory.current(0)

   def Product_add(self, event=""):
        
        #Vegetables
        if self.ComboSubCategory.get() == "Leafy":
            self.ComboProduct.config(value=self.Leafy)
            self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Root":
            self.ComboProduct.config(value=self.Root)
            self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Nightshade":
            self.ComboProduct.config(value=self.Nightshade)
            self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Allium":
            self.ComboProduct.config(value=self.Allium)
            self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Tuber":
            self.ComboProduct.config(value=self.Tuber)
            self.ComboProduct.current(0)

        
        #Fruits
        elif self.ComboSubCategory.get() == "Citrus":
             self.ComboProduct.config(value=self.Citrus)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Berries":
             self.ComboProduct.config(value=self.Berries)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Tropical":
             self.ComboProduct.config(value=self.Tropical)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Pome":
             self.ComboProduct.config(value=self.Pome)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Melons":
             self.ComboProduct.config(value=self.Melons)
             self.ComboProduct.current(0)


        #Dairy Products
        elif self.ComboSubCategory.get() == "Milk":
             self.ComboProduct.config(value=self.Milk)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Curd":
             self.ComboProduct.config(value=self.Curd)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Cheese":
             self.ComboProduct.config(value=self.Cheese)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Butter":
             self.ComboProduct.config(value=self.Butter)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Paneer":
             self.ComboProduct.config(value=self.Paneer)
             self.ComboProduct.current(0)
    

       #Household Essential
        elif self.ComboSubCategory.get() == "Cleaning":
             self.ComboProduct.config(value=self.Cleaning)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Personal Care":
             self.ComboProduct.config(value=self.PersonalCare)
             self.ComboProduct.current(0)     

        elif self.ComboSubCategory.get() == "Laundry":
             self.ComboProduct.config(value=self.Laundry)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Kitchen":
             self.ComboProduct.config(value=self.Kitchen)
             self.ComboProduct.current(0)
        
        elif self.ComboSubCategory.get() == "Toiletries":
             self.ComboProduct.config(value=self.Toiletries)
             self.ComboProduct.current(0)

        #Snacks
        elif self.ComboSubCategory.get() == "Chips":
             self.ComboProduct.config(value=self.Chips)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Biscuits":
             self.ComboProduct.config(value=self.Biscuits)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Namkeen":
             self.ComboProduct.config(value=self.Namkeen)
             self.ComboProduct.current(0)
        
        elif self.ComboSubCategory.get() == "Chocolates":
             self.ComboProduct.config(value=self.Chocolates)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Noodles":
             self.ComboProduct.config(value=self.Noodles)
             self.ComboProduct.current(0)


        #Drinks
        elif self.ComboSubCategory.get() == "Soft Drinks":
             self.ComboProduct.config(value=self.SoftDrinks)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Juices":
             self.ComboProduct.config(value=self.Juices)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Energy Drinks":
             self.ComboProduct.config(value=self.EnergyDrinks)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Flavored Water":
             self.ComboProduct.config(value=self.FlavoredWater)
             self.ComboProduct.current(0)

        elif self.ComboSubCategory.get() == "Milk-Based":
             self.ComboProduct.config(value=self.MilkBased)
             self.ComboProduct.current(0)

   def price(self,event=""):

        # Leafy
        if  self.ComboProduct.get() == "Spinach":
            self.ComboPrice.config(value=self.price_spinach)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Coriander":
            self.ComboPrice.config(value=self.price_coriander)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Methi":
            self.ComboPrice.config(value=self.price_methi)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Root
        elif self.ComboProduct.get() == "Carrot":
            self.ComboPrice.config(value=self.price_carrot)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Beetroot":
            self.ComboPrice.config(value=self.price_beetroot)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Radish":
            self.ComboPrice.config(value=self.price_radish)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Nightshade
        elif self.ComboProduct.get() == "Brinjal":
            self.ComboPrice.config(value=self.price_brinjal)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Tomato":
            self.ComboPrice.config(value=self.price_tomato)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Capsicum":
            self.ComboPrice.config(value=self.price_capsicum)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Allium
        elif self.ComboProduct.get() == "Onion":
            self.ComboPrice.config(value=self.price_onion)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Garlic":
            self.ComboPrice.config(value=self.price_garlic)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Spring Onion":
            self.ComboPrice.config(value=self.price_springonion)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Tuber
        elif self.ComboProduct.get() == "Potato":
            self.ComboPrice.config(value=self.price_potato)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Sweet Potato":
            self.ComboPrice.config(value=self.price_sweetpotato)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Yam":
            self.ComboPrice.config(value=self.price_yam)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Citrus
        elif self.ComboProduct.get() == "Orange":
            self.ComboPrice.config(value=self.price_orange)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Lemon":
            self.ComboPrice.config(value=self.price_lemon)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Mosambi":
            self.ComboPrice.config(value=self.price_mosambi)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Berries
        elif self.ComboProduct.get() == "Strawberry":
            self.ComboPrice.config(value=self.price_strawberry)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Blueberry":
            self.ComboPrice.config(value=self.price_blueberry)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Raspberry":
            self.ComboPrice.config(value=self.price_raspberry)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Tropical
        elif self.ComboProduct.get() == "Mango":
            self.ComboPrice.config(value=self.price_mango)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Banana":
            self.ComboPrice.config(value=self.price_banana)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Papaya":
            self.ComboPrice.config(value=self.price_papaya)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Pome
        elif self.ComboProduct.get() == "Apple":
            self.ComboPrice.config(value=self.price_apple)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Pear":
            self.ComboPrice.config(value=self.price_pear)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Pomegranate":
            self.ComboPrice.config(value=self.price_pomegranate)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Melons
        elif self.ComboProduct.get() == "Watermelon":
            self.ComboPrice.config(value=self.price_watermelon)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Muskmelon":
            self.ComboPrice.config(value=self.price_muskmelon)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Cantaloupe":
            self.ComboPrice.config(value=self.price_cantaloupe)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Milk
        elif self.ComboProduct.get() == "Toned Milk":
            self.ComboPrice.config(value=self.price_tonedmilk)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Full Cream":
            self.ComboPrice.config(value=self.price_fullcream)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Flavored Milk":
            self.ComboPrice.config(value=self.price_flavoredmilk)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Curd
        elif self.ComboProduct.get() == "Plain Curd":
            self.ComboPrice.config(value=self.price_plaincurd)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Greek Yogurt":
            self.ComboPrice.config(value=self.price_greekyogurt)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Flavored Yogurt":
            self.ComboPrice.config(value=self.price_flavoredyogurt)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Cheese
        elif self.ComboProduct.get() == "Cheddar":
            self.ComboPrice.config(value=self.price_cheddar)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Mozzarella":
            self.ComboPrice.config(value=self.price_mozzarella)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Processed":
            self.ComboPrice.config(value=self.price_processed)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Butter
        elif self.ComboProduct.get() == "Salted":
            self.ComboPrice.config(value=self.price_salted)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Unsalted":
            self.ComboPrice.config(value=self.price_unsalted)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Garlic Butter":
            self.ComboPrice.config(value=self.price_garlicbutter)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Paneer
        elif self.ComboProduct.get() == "Fresh Paneer":
            self.ComboPrice.config(value=self.price_freshpaneer)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Malai Paneer":
            self.ComboPrice.config(value=self.price_malaipaneer)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Tofu":
            self.ComboPrice.config(value=self.price_tofu)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Cleaning
        elif self.ComboProduct.get() == "Floor Cleaner":
            self.ComboPrice.config(value=self.price_floorcleaner)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Toilet Cleaner":
            self.ComboPrice.config(value=self.price_toiletcleaner)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Glass Cleaner":
            self.ComboPrice.config(value=self.price_glasscleaner)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Personal Care
        elif self.ComboProduct.get() == "Soap":
            self.ComboPrice.config(value=self.price_soap)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Shampoo":
            self.ComboPrice.config(value=self.price_shampoo)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Face Wash":
            self.ComboPrice.config(value=self.price_facewash)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Laundry
        elif self.ComboProduct.get() == "Detergent Powder":
            self.ComboPrice.config(value=self.price_detergentpowder)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Liquid Detergent":
            self.ComboPrice.config(value=self.price_liquiddetergent)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Fabric Softener":
            self.ComboPrice.config(value=self.price_fabricsoftener)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Kitchen
        elif self.ComboProduct.get() == "Dishwash Liquid":
            self.ComboPrice.config(value=self.price_dishwashliquid)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Scrub Pad":
            self.ComboPrice.config(value=self.price_scrubpad)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Aluminum Foil":
            self.ComboPrice.config(value=self.price_aluminumfoil)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Toiletries
        elif self.ComboProduct.get() == "Toilet Paper":
            self.ComboPrice.config(value=self.price_toiletpaper)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Handwash":
            self.ComboPrice.config(value=self.price_handwash)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Tissue Box":
            self.ComboPrice.config(value=self.price_tissuebox)
            self.ComboPrice.current(0)
            self.qty.set(1)


        # Chips
        elif self.ComboProduct.get() == "Lays":
            self.ComboPrice.config(value=self.price_lays)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Pringles":
            self.ComboPrice.config(value=self.price_pringles)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Kurkure":
            self.ComboPrice.config(value=self.price_kurkure)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Biscuits
        elif self.ComboProduct.get() == "Parle-G":
            self.ComboPrice.config(value=self.price_parleg)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Oreo":
            self.ComboPrice.config(value=self.price_oreo)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Bourbon":
            self.ComboPrice.config(value=self.price_bourbon)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Namkeen
        elif self.ComboProduct.get() == "Aloo Bhujia":
            self.ComboPrice.config(value=self.price_aloobhujia)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Moong Dal":
            self.ComboPrice.config(value=self.price_moongdal)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Chana Dal":
            self.ComboPrice.config(value=self.price_chanadal)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Chocolates
        elif self.ComboProduct.get() == "Dairy Milk":
            self.ComboPrice.config(value=self.price_dairymilk)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "KitKat":
            self.ComboPrice.config(value=self.price_kitkat)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "5 Star":
            self.ComboPrice.config(value=self.price_fivestar)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Noodles
        elif self.ComboProduct.get() == "Maggi":
            self.ComboPrice.config(value=self.price_maggi)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Yippee":
            self.ComboPrice.config(value=self.price_yippee)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Top Ramen":
            self.ComboPrice.config(value=self.price_topramen)
            self.ComboPrice.current(0)
            self.qty.set(1)


        # Soft Drinks
        elif self.ComboProduct.get() == "Coca-Cola":
            self.ComboPrice.config(value=self.price_cocacola)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Pepsi":
            self.ComboPrice.config(value=self.price_pepsi)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Sprite":
            self.ComboPrice.config(value=self.price_sprite)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Juices
        elif self.ComboProduct.get() == "Mango Juice":
            self.ComboPrice.config(value=self.price_mangojuice)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Orange Juice":
            self.ComboPrice.config(value=self.price_orangejuice)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Mixed Fruit Juice":
            self.ComboPrice.config(value=self.price_mixedfruitjuice)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Energy Drinks
        elif self.ComboProduct.get() == "Red Bull":
            self.ComboPrice.config(value=self.price_redbull)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Monster":
            self.ComboPrice.config(value=self.price_monster)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Glucon-D":
            self.ComboPrice.config(value=self.price_glucond)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Flavored Water
        elif self.ComboProduct.get() == "Lemon Water":
            self.ComboPrice.config(value=self.price_lemonwater)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Mint Water":
            self.ComboPrice.config(value=self.price_mintwater)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Cucumber Water":
            self.ComboPrice.config(value=self.price_cucumberwater)
            self.ComboPrice.current(0)
            self.qty.set(1)

        # Milk-Based
        elif self.ComboProduct.get() == "Chocolate Milk":
            self.ComboPrice.config(value=self.price_chocolatemilk)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Badam Milk":
            self.ComboPrice.config(value=self.price_badammilk)
            self.ComboPrice.current(0)
            self.qty.set(1)

        elif self.ComboProduct.get() == "Rose Milk":
            self.ComboPrice.config(value=self.price_rosemilk)
            self.ComboPrice.current(0)
            self.qty.set(1)




if __name__ == "__main__":
    from tkinter import Tk
    root = Tk()
    Login(root)
    root.mainloop()