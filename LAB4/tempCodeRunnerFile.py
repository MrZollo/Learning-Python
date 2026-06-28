def update_employee():
    try:
        id_val = emp_id.get()
        name_val = emp_name.get()
        mobile_val = mobile.get()
        salary_val = salary.get()

        if not id_val or not name_val or not mobile_val or not salary_val:
            messagebox.showerror("Error", "Please fill in all fields.")
        else:
            # Ask for confirmation before updating
            confirm = messagebox.askyesno("Confirm Update", "Are you sure you want to update Employee ID {}?".format(id_val))
            if confirm:
                sql = "UPDATE registration SET empname = %s, mobile = %s, salary = %s WHERE id = %s"
                val = (name_val, mobile_val, salary_val, id_val)
                cursor.execute(sql, val)
                conn.commit()
                messagebox.showinfo("Success", "Employee updated successfully!")
                clear_fields()
                refresh_table()
    except Exception as e:
        messagebox.showerror("Error", str(e))
