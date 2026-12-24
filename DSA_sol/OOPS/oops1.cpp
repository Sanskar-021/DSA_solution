#include <iostream>
#include<string>
using namespace std;

class teacher {

private:
double salary;


public:
    // attributes
    string name;
    string dept;
    string subject;

    
    //methods

    void changeDept(string newDept){
        dept = newDept;

    }

    void setsalary(double s){
        salary = s;
    }

    double getsalary(){
        return salary;
    }



};

class account{

    private:
    string passward;
    double balance; //Data Hiding
    public:
    string accountno;
    string username;
    
};

int main(){
    teacher t1;
    t1.name = "Sanskar";
    t1.subject = "C++";
    t1.dept = "Computer Science";
    t1.setsalary(25000);//we does not do set the value of salary directly like salary = 25000;
   

    cout<<t1.name;
    cout<<t1.getsalary();


      





    return 0;



}



