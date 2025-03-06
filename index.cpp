#include <iostream>


// int main() {

//     // int data type stores a whole number
//     int x; //declaration
//     x = 5; //assignment
//     int age = 21; // combine bothh steps

//     //double data type for storing numbers that contain decimal places
//     double temperature = 34.6;


//     // char data type for storing single characters
//     char grade = 'A';
//     char currency = '$';

//     // boolean data type true of false
//     bool isForSale = false;
//     bool isStudent = true;

//     //string data type for storing multiple characters(a sequence of text)
//     std::string day = "Tuesday";
//     std::string sport = "Football";
//     std::string name = "Emmanuel Wambua";

//     // std::cout << "Hello " << name << " you are " << age << " years old\n"; // How to output

//     //const key word(Defines the value of a constant that prevent reassignment)
//     const double PI = 3.142; // value of PI cannot be re assigned later in the program 
//     double radius = 10;
//     double circumference = 2 * PI * radius;

//     // std::cout << circumference << "cm";

//     // accepting user input( cin >>(extraction operator))
//     std::string FirstName;

//     std::cout << "What is your First Name? \n";
//     std::cin >> FirstName;

//     std::cout << " Your first name is " << FirstName << " am I right?";

//     return 0;

// }

int main() {

    // if statements
    // int age;
    // std::cout << "Enter your age: ";
    // std::cin >> age;

    // if (age >= 18){
    //     std::cout << "You are legal!!";
    // }
    // else if (age < 0){
    //     std::cout << "Stop playing Bro!";
    // }
    // else {
    //     std::cout << "You are not allowed";
    // }

    // switch statements
    int month;
    std::cout <<  "Enter the month(1-12)";
    std::cin >> month;

    switch (month)
    {
    case 1:
        std::cout << "The month is January";
        break;
    case 2:
        std::cout << "The month is February";
        break;
    case 3:
        std::cout << "The month is March";
        break;
    case 4:
        std::cout << "The month is April";
        break;    
    case 5:
        std::cout << "The month is May";
        break;
    case 6:
        std::cout << "The month is June";
        break;
    case 7:
        std::cout << "The month is July";
        break;
    case 8:
        std::cout << "The month is August";
        break;
    case 9:
        std::cout << "The month is September";
        break;
    case 10:
        std::cout << "The month is October";
        break;
    case 11:
        std::cout << "The month is November";
        break;
    case 12:
        std::cout << "The month is December";
        break;
    default:
        std::cout << "Please enter a valid month!!!";
        break;
    }

    return 0;
}