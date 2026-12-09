class cls_nsr_technologies():

    nsr="\nWelcome to NSR Technologies"

    n1 = "\nNSR Technologies provides training on below databases:"
    n2 = "\nNSR Technologies provides training on below languages:"
    n3 = "\nNSR Technologies provides training on below ETL Tools:"


    def database(self):
        db1 = "Oracle"
        db2 = "snowflake"

        print(self.nsr)
        print(self.n1)
        print(db1)
        print(db2)

    def languages(self):
        L1 = "JAVA"
        L2 = "Python"

        print(self.n2)
        print(L1)
        print(L2)

    def ETL_Tools(self):
        e1 = "Informatica"
        e2 = "Talend"

        print(self.n3)
        print(e1)
        print(e2)

obj_cls_nsr_technologies = cls_nsr_technologies()

obj_cls_nsr_technologies.database()
obj_cls_nsr_technologies.languages()
obj_cls_nsr_technologies.ETL_Tools()
