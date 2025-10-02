from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee, Department
from .forms import EmployeeForm

# List employees (with optional department filter)
def employee_list(request):
    dept_id = request.GET.get('department')
    if dept_id:
        employees = Employee.objects.filter(department_id=dept_id)
    else:
        employees = Employee.objects.all()
    departments = Department.objects.all()
    return render(request, 'employees/employee_list.html', {'employees': employees, 'departments': departments})

# Add employee
def employee_add(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'employees/employee_form.html', {'form': form})

# Update employee
def employee_update(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    if request.method == "POST":
        form = EmployeeForm(request.POST, instance=emp)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=emp)
    return render(request, 'employees/employee_form.html', {'form': form})

# Delete employee
def employee_delete(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    emp.delete()
    return redirect('employee_list')
