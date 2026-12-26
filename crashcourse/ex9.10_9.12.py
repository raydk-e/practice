# 9-10. Imported Restaurant: Using your latest Restaurant class, store it in a mod
# ule . Make a separate file that imports Restaurant . Make a Restaurant instance,
# and call one of Restaurant’s methods to show that the import statement is work
# ing properly .
from restaurant import Restaurant

restaurant1 = Restaurant("Goutam", "thai")
restaurant1.describe_restaurant()
restaurant1.available_flavors()

# 9-11. Imported Admin: Start with your work from Exercise 9-8 (page 178) .
# Store the classes User, Privileges, and Admin in one module . Create a sepa
# rate file, make an Admin instance, and call show_privileges() to show that
# everything is working correctly .

from user_admin_priv import Admin

admin = Admin('Bana','Chatterjee', 31, 'Matric', ['speaking', 'acting'])
admin.describe_user()
admin.admin_privileges.show_privileges()




# 9-12. Multiple Modules: Store the User class in one module, and store the
# Privileges and Admin classes in a separate module . In a separate file, create
# an Admin instance and call show_privileges() to show that everything is still
# working correctly

from admin_priv import Admin

admin = Admin('Pakan','Dutta', 36, 'Under Matric', ['dancing', 'driving'])
admin.describe_user()
admin.admin_privileges.show_privileges()


