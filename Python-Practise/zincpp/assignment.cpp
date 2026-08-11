#include <iostream> 
#include <cmath>
using namespace std;

int main(){

    // int number;
    // double squareRoot;
    // // int factorial = 1;

    // cout << "Please input a number: ";
    // cin >> number;
    
    // for( number; number >= 1; number--){
    //     factorial *= number;
    // }

    // cout << "The number! is " << factorial;
    
    // if(number >= 0){
    //     squareRoot = sqrt(number);
    //     cout << "The square root of " << number << " is " << squareRoot;
    // }
    // else{
    //     cout << "Please enter a positive number!!";
    // }

    for(int i = 10; i >= 0; i--){
        if(i == 5){
            cout << "number skipped\n";
        }
        else{
            cout << "number " << i << " then\n";
        }
    }


    return 0;

}