from django.shortcuts import render,redirect
from .models import Student
from .forms import StudentForm
from django.views import View

class StudentListView(View):

    def get(self,request,*args, **kwargs):

        qs=Student.objects.all()

        return render(request,'stud_list.html',{"data":qs})

class StudentCreateView(View):

    def get(self,request,*args, **kwargs):

        form_instance=StudentForm()

        return render(request,"stud_create.html",{"form":form_instance})

    def post(self,request,*args, **kwargs):

        form_instance=StudentForm(request.POST)

        if form_instance.is_valid():

            data=form_instance.cleaned_data

            Student.objects.create(**data)

            return redirect("stud-list")
        
        else:

            return render(request,"stud_create.html",{"form":form_instance})

class StudentDetailView(View):

    def get(self,request,*args, **kwargs):

        form_instance=StudentForm()

        id=kwargs.get("pk")

        qs=Student.objects.get(id=id)

        return render (request,"stud_detail.html",{"data":qs})
    
class StudentDetailView(View):

    def get(self,request,*args, **kwargs):

        form_instance=StudentForm()

        id=kwargs.get("pk")

        qs=Student.objects.get(id=id)

        return render (request,"stud_detail.html",{"data":qs})   

class StudentUpdateView(View):

    def get(self,request,*args, **kwargs):
        
        id=kwargs.get("pk")

        student_object=Student.objects.get(id=id)

        dictionary={

            "name":student_object.name,

            "grade":student_object.grade,

            "mark":student_object.mark,

            "school":student_object.school,

            "standard":student_object.standard,

            "division":student_object.division,

            # "producer":student_object.producer
        }

        form_instance=StudentForm(initial=dictionary)

        return render(request,"student_edit.html",{"form":form_instance})

    def post(self,request,*args, **kwargs):

        form_instace=StudentForm(request.POST)

        id=kwargs.get("pk")

        if form_instace.is_valid():

            data=form_instace.cleaned_data

            Student.objects.filter(id=id).update(**data)

            return redirect("stud-list")

        else:

            return render(request,"student_edit.html",{"form":form_instace})

class StudentDeleteView(View):

    def get(self,request,*args, **kwargs):

        id=kwargs.get("pk")

        Student.objects.get(id=id).delete()

        return redirect("stud-list")             