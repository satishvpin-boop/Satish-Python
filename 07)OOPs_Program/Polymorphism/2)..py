class nsr_bng_branch():

    bng_branch ="\nNSRTechnologies Bangalore branch providesthe following courses"

    def courses(self):
        course = {"Testing":"ETL Testing",
                  "Database" : "Snowflake"
                  "Languages":"Python"
                  }

        print(self.bng_branch)

        for  i in courses :
            print(course[i])


class nsr_hyd_branch():

    hyd_branch = "\nNSR Technologies Hyderabad branch provides the following courses"

    def courses(self):
        course = {"Automation":"Python",
                  "Tools" : "Informatica"
                  "Cloud":"AWS (S3)"
                  }

        print(self.hyd_branch)

        for  a in courses : 
            print(course[a])


class nsr_chn_branch():

    hyd_branch = "\nNSR Technologies Chennai branch provides the following courses"

    def courses(self):
        course = {"Mobile":"Mobile Testing",
                  "API" : "API Testing"
                  }

        print(self.bng_branch)

        for  x in courses :
            print(course[x])

#************************************CLASSES COMPLETED*************************************************


obj_nsr_hyd_branch = nsr_hyd_branch()

obj_nsr_bng_branch = nsr_bng_branch()

obj_nsr_chn_branch = nsr_chn_branch()


for obj in (obj_nsr_bng_branch,obj_nsr_hyd_branch,obj_nsr_chn_branch):
    obj.courses()


#obj_nsr_hyd_branch.courses()
#obj_nsr_bng_branch.courses()
#obj_nsr_chn_branch.courses()



