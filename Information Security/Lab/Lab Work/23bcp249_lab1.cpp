#include <iostream>
#include <string>
using namespace std;


string encrypt(string text, int key) {
    string result = "";

    for (int i = 0; i < text.length(); ++i) {
        char c = text[i];

        
        int effectiveKey = (key + text.length()) % 26;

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

        int effectiveKey = (key + cipher.length()) % 26;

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

    cout << "Enter the plaintext: "<<endl;
    cin >> plaintext;

    cout << "Enter the key : "<<endl;
    cin >> key;

    string encrypted = encrypt(plaintext, key);
    string decrypted = decrypt(encrypted, key);

    cout << "\nEncrypted Text: "<<encrypted<<endl;
    cout << "Decrypted Text: "<<decrypted<<endl;

    return 0;
}
