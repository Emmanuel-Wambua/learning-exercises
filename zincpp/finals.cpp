#include <iostream>
using namespace std;

void playgame(){
    cout << "You are now playing a normal game\n";
}

void playmultiplayer(){
    cout << "You are now playing multiplayer\n";
}

void exitgame(){
    cout << "You have chosen to stop playing\n";
}

int main(){

    int input;

    do
    {
        cout << "1.Play game\n";
        cout << "2.Play Multiplayer\n";
        cout << "3.Exit game\n";

        cout << "Choose an option(1-3): ";
        cin >> input;

        switch (input)
        {
        case 1:
            playgame();
            break;
        case 2:
            playmultiplayer();
            break;
        case 3:
            exitgame();
            break;
        default:
            cout << "Please choose a valid option(1-3)\n__";
            break;
        }

    } while (input != 3);
    

    
    return 0;
    
}