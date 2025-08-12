#include <iostream>
#include <cctype>
using namespace std;

int main() {
    string plaintext = "";
    string keyword;

    cout << "Enter a keyword: ";
    cin >> keyword;

    // Convert to uppercase and replace J with I
    for(char &c : keyword){
        c=toupper(c);
        if(c == 'J'){
            c == 'I';
        }
    }

    cout << "Enter a plaintext to encrypt: ";
    cin >> plaintext;

    char matrix[5][5];
    int count[26] = {0}; // for A-Z
    int index = 0;

    // Step 1: Add keyword letters to matrix
    for(char c:keyword){
        if(isalpha(c) && count[c - 'A']==0){
            matrix[index/5][index%5]=c;
            count[c - 'A']=1;
            index++;
        }
    }


    // Step 2: Add remaining letters of alphabet
    for(char c='A'; c<='Z'; c++){
        if(c == 'J') continue;
        if(count[c - 'A']==0){
            matrix[index/5][index%5]=c;
            count[c-'A']=1;
            index++;
        }
    }

    // Step 3: Print matrix
    cout << "\nPlayfair Cipher Matrix:\n";
    for (int i = 0; i < 5; i++) {
        for (int j = 0; j < 5; j++) {
            cout << matrix[i][j] << " ";
        }
        cout << endl;
    }

    return 0;
}
