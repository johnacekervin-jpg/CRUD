from flask import Blueprint, render_template, request, redirect, url_for, flash
from .models import db, Employee
from config import Config

app = Blueprint("cruds", __name__, url_prefix ="/cruds")

@app.route('/')
def index():
    employee = Employee.query.all()
    return render_template('admin/index.html',employee=employee)

@app.route('/add', methods=['GET', 'POST'])
def add_employee():
    if request.method == 'POST':
        name = request.form['name']
        membership = request.form['membership']
        rate = request.form['rate']
        hours = request.form['hours']
        new_employee = Employee(name=name,  membership=membership, rate=rate, hours=hours)
        db.session.add(new_employee)
        db.session.commit()
        flash('employee added successfully!')
        return redirect(url_for('cruds.index'))
    return render_template('admin/add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_employee(id):
    employee = Employee.query.get_or_404(id)
    if request.method == 'POST':
        employee.name = request.form['name']
        employee.membership = request.form['membership']
        employee.rate = request.form['rate']
        employee.hours = request.form['hours']
        db.session.commit()
        flash('employee updated successfully')
        return redirect(url_for('cruds.index'))
    return render_template('admin/edit.html', employee=employee)

@app.route('/delete/<int:id>')
def delete_employee(id):
    employee = Employee.query.get_or_404(id)
    db.session.delete(employee)
    db.session.commit()
    flash('Employee deleted successfully!')
    return redirect(url_for('cruds.index'))

if __name__ == '__main__':
    app.run(debug=True)