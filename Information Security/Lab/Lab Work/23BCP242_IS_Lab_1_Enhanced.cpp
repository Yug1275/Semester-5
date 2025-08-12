#include <iostream>
#include <string>
using namespace std;


string encrypt(string text, int key) {
    string result = "";

    for (int i = 0; i < text.length(); ++i) {
        char c = text[i];

        
        int effectiveKey = (key + i*i) % 26;

        if (isupper(c)) {
            result += char((c - 'A' + effectiveKey) % 26 + 'A');
        }
        else if (islower(c)) {
            result += char((c - 'a' + effectiveKey) % 26 + 'a');
        }
        else {
            result += c;
        }
    }
    return result;
}


string decrypt(string cipher, int key) {
    string result = "";

    for (int i = 0; i < cipher.length(); ++i) {
        char c = cipher[i];

        int effectiveKey = (key + i*i) % 26;

        if (isupper(c)) {
            result += char((c - 'A' - effectiveKey + 26) % 26 + 'A');
        }
        else if (islower(c)) {
            result += char((c - 'a' - effectiveKey + 26) % 26 + 'a');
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
    cin >> plaintext;

    cout << "Enter the key (base shift value): ";
    cin >> key;

    string encrypted = encrypt(plaintext, key);
    string decrypted = decrypt(encrypted, key);

    cout << "\nEncrypted Text: "<<encrypted<<endl;
    cout << "Decrypted Text: "<<decrypted<<endl;

    return 0;
}
