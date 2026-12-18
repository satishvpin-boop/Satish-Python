class cls_nsr_bng_branch():

    bng_branch = "\nNSR Technologies Banagalore branch provides the following courses"

    def courses(self):
        course = {"Testing" : "ETL Testing",
                  "Database" : "snowflake",
                  "Languages":"Python"
                  }

        print(self.bng_branch)
       
        for i  in course:
           print(course[i])

class cls_nsr_hyd_branch(cls_nsr_bng_branch):

    hyd_branch = "\nNSR Technologies Banagalore branch provides the following courses"

    def courses(self):         # parent and  child both have same method courses  , always child method executes so we should have different method
       course = {"Automation":"Python",
                  "Tools" : "Informatica",
                  "Cloud":"AWS (S3)"
                  }

        print(self.hyd_branch)

        for  a in course : 
            print(course[a])

obj_cls_nsr_hyd_branch = cls_nsr_hyd_branch()
obj_cls_nsr_hyd_branch.courses() 
