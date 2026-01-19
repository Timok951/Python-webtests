from faker import Faker 
import io
from locust import HttpUser, task, SequentialTaskSet, TaskSet, constant_throughput, between
import random
import faker_commerce

fake = Faker("ru_RU")
fake.add_provider(faker_commerce.Provider)

#FirstTask
class UserTests(SequentialTaskSet):
#will be executed in order that they are declared, can be repeated by the amount givenby the integers
        def on_start(self): #called for each simulated user when they start
                self.client.headers = {"Authorization": 'Basic QWRtaW46TmFpbDE4MjU2'}

        @task
        def see_users(self):
            self.client.get("api/user/")

        @task
        def see_user(self):
               self.client.get("api/user/?1")

class CategoryTest(TaskSet):#Taskset task willl be executed than than thread will sleep wait time in class user
#main advance calling self.interrupt
       
        def on_start(self):
            self.client.headers = {"Authorization": "Basic QWRtaW46TmFpbDE4MjU2"}
        
        @task(5)#weight how likely task will choose
        def add_category(self):
               category = {
                    "name":fake.ecommerce_category(),
                    "description": fake.text()
               }
               self.client.post("api/category/", json = category)
        
        @task(5)
        def add_product_type(self):
               product_type = {
                      "name":fake.ecommerce_material(),
                      "discount":fake.random_int(1,100)
               }

               self.client.post("api/product_type/", json = product_type)

class ProducerTest(TaskSet):
       
        def on_start(self):
            self.client.headers = {"Authorization": "Basic QWRtaW46TmFpbDE4MjU2"}

        @task(5)
        def add_producer(self):
               producer = {
                      "name":fake.ecommerce_name(),
                      "description":fake.text()

               }

               self.client.post("api/producer/", json = producer)
        
        @task 
        def see_producer(self):
               self.client.get("api/producer/")
             
       

class WebsiteUser(HttpUser):
        wait_time = constant_throughput(0.1)#time between every tasks, can input time between. constant_throughput for an adaptive time that ensurest the task runs at most x times per second

        tasks = [
                UserTests,
                CategoryTest,
                ProducerTest
        ]


        

#to start locust -f .\locustile.py

"""
for i in range(15):
   print (fake.email(domain="isipt"))

image_bytes = fake.image()

imag = Image.open(io.BytesIO(image_bytes)) """

""" class StudentTests(TaskSet):
    def on_start(self):
        self.client.post("/login/", data={
            "username":"admin",
            "password": "Qwerty_123"
        }) 

        @task 
        def add_student(self):
            student_data = {
                "name":fake.middle_name_male(),
                "firstname":fake.first_name_male(),
                "lastName": fake.last_name_male(),
                "corpEmail": fake.email(domain="mpt.ru"),
                "university": random.choice([
                    "c3c273984",
                    "jdaho8348",
                    "hslf3uhfslh"
                ]),
                "pasport.series":str(fake.random_int(min=1000, max=9999)),
                "pasport.number":str(fake.random_int(min=1000, max=9999))

            }

            @task(3)
            def view_items(self):
                for item_id in range(10):
                    self.client.get(f"item?id={item_id}", name="/item")
                    time.sleep(1)

            self.client.post("/students/add", data=student_data)


class WebsiteUser(HttpUser):
    wait_time = constant_throughput(2)

    tasks = [
        StudentTests
    ] """