#include <iostream>
using namespace std;

int main (){
    char vowels;
    cout << "Please type in a vowel of your choice: ";
    cin >> vowels;

    switch (vowels)
    {
    case  'a':
        cout << "The letter 'a' is the first vowel";
        break;
    case  'b':
        cout << "The letter 'b' is the second vowel";
        break;
    case  'c':
        cout << "The letter 'c' is the third vowel";
        break;
    case  'd':
        cout << "The letter 'd' is the fourth vowel";
        break;
    case  'e':
        cout << "The letter 'e' is the fifth vowel";
        break;
    default:
        cout << "Please enter a vowel!!";
        break;
    }


}