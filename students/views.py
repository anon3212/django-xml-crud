from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from lxml import etree
from .models import Student
from .utils import dict_to_xml, xml_error


#create
@csrf_exempt
def create_student(request):
    if request.method == "POST":
        try:
            xml_data = etree.fromstring(request.body)
            
       
            name = xml_data.find(".//name").text
            email = xml_data.find(".//email").text
            age = xml_data.find(".//age").text
            
          
            
            student = Student.objects.create(
                name=name,
                email=email,
                age=age
            )
            
            return HttpResponse(
                dict_to_xml({
                    "id": student.id,
                    "name": student.name,
                    "email": student.email,
                    "age": student.age,
                }, "student"),
                content_type="application/xml",
                status=201
            )
        
        except Exception as e:
            print("Error", e)
            return HttpResponse(
                
                xml_error("Invalid XML"),
                content_type="application/xml",
                status=400
            )
            
#Get
def get_student(request, id):
    try:
        student = Student.objects.get(id=id)
        return HttpResponse(
            dict_to_xml({
                "id": student.id,
                "name": student.name,
                "email": student.email,
                "age": student.age
            }, "student"),
            content_type="application/xml"
        )
    except Student.DoesNotExist:
        return HttpResponse(
            xml_error("Student not found"),
            content_type="application/xml",
            status=404
        )
        
#update
@csrf_exempt
def update_student(request, id):
    if request.method == "PUT":
        try:
            student = Student.objects.get(id=id)
            xml_data = etree.fromstring(request.body)

            student.name = xml_data.find("name").text
            student.email = xml_data.find("email").text
            student.age = xml_data.find("age").text
            student.save()

            return HttpResponse(
                dict_to_xml({"message": "Updated successfully"}),
                content_type="application/xml"
            )
        except:
            return HttpResponse(
                xml_error("Error updating"),
                content_type="application/xml",
                status=400
            )
            
#delete
@csrf_exempt
def delete_student(request, id):
    if request.method == "DELETE":
        try:
            student = Student.objects.get(id=id)
            student.delete()

            return HttpResponse(
                dict_to_xml({"message": "Deleted successfully"}),
                content_type="application/xml"
            )
        except:
            return HttpResponse(
                xml_error("Student not found"),
                content_type="application/xml",
                status=404
            )
