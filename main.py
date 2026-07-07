from fastapi import FastAPI,HTTPException

app = FastAPI()

students = [
    {"id": 1, "name": "Akhil", "course": "Python", "city": "Hyderabad"},
    {"id": 2, "name": "Sai", "course": "FastAPI", "city": "Vijayawada"},
    {"id": 3, "name": "Ravi", "course": "SQL", "city": "Guntur"},
    {"id": 4, "name": "Kiran", "course": "Python", "city": "Vizag"},
    {"id": 5, "name": "Meena", "course": "FastAPI", "city": "Chennai"}
]


@app.get('/students')
def get_students():
    return students

@app.get('/students/topper')
def get_topper_student():
    return{
        "name":"Ritashi",
        "rank":"last"
    }

@app.get('/students')
def get_students(course:str|None =None):
    if course is not None:
        filter_students =[]

        for students in students:
            if students['course'].lower()==course.lower():
                filter_students.append(students)
        return filter_students
    return students

@app.get('/students')
def get_students(course:str|None = None, city:str |None = None):
    filter_students = students
    if course is not None :
        filter_students =[
            student for student in filter_students
            if student ["course"].lower ()==course .lower()
        ]

    if city  is not None :
        filter_students =[
            student for student in filter_students
            if student ["city"].lower ()==city.lower()
        ]    
    return filter_students    
        
@app.get('/students/{student_id}')
def get_student_by_id(student_id: int):
    for student in students:
        if student["id"]==student_id:
            return student
    raise HTTPException(status_code=404,datail="student not found")   


products = [
    {"id": 1, "name": "Asus", "category": "Electronics", "price": 50000},
    {"id": 2, "name": "Dell", "category": "Electronics", "price": 60000},
    {"id": 3, "name": "iPhone", "category": "Mobiles", "price": 80000},
    {"id": 4, "name": "Samsung TV", "category": "Electronics", "price": 45000},
    {"id": 5, "name": "Nike Shoes", "category": "Fashion", "price": 5000},
    {"id": 6, "name": "Office Chair", "category": "Furniture", "price": 12000},
    {"id": 7, "name": "Water Bottle", "category": "Kitchen", "price": 500},
    {"id": 8, "name": "Notebook", "category": "Stationery", "price": 100}
]

@app.get('/products')
def get_products(category:str|None=None):
    if category is not None:
        filter_products=[]

        for product in products:
            if product['category'].lower()==category.lower():
                filter_products.append(product)
        return filter_products
    
    return products
