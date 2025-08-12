#include <iostream>
#include <string>
using namespace std;


string encrypt(string text, int key) {
    string result = "";

    for (char c : text) {
        if (isupper(c)) {
            result += char(int((c - 'A' + key) % 26 + 'A'));
        }
        else if (islower(c)) {
            result += char(int((c - 'a' + key) % 26 + 'a'));
        }
        else {
            result += c;
        }
    }
    return result;
}


string decrypt(string cipher, int key) {
    string result = "";

    for (char c : cipher) {
        if (isupper(c)) {
            result += char(int((c - 'A' - key + 26) % 26 + 'A'));
        }
        else if (islower(c)) {
            result += char(int((c - 'a' - key + 26) % 26 + 'a'));
        }
        else {
            result += c;
        }
    }
    return result;
}

int main() {
    string plaintext;
    int key;

    cout<<"Name:Yug Patel"<<endl;
    cout<<"Roll No: 23BCP242"<<endl;

    cout << "Enter the plaintext: ";
    cin>>plaintext;

    cout << "Enter the key (shift value): ";
    cin >> key;

    string encrypted = encrypt(plaintext, key);
    string decrypted = decrypt(encrypted, key);

    cout << "\nEncrypted Text: " << encrypted << endl;
    cout << "Decrypted Text: " << decrypted << endl;

    return 0;
}
