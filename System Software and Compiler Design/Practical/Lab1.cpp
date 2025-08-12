#include<iostream>
using namespace std;

int main(){

    string s;
    cout<<"Enter any string.";
    cin>>s;

    int l=s.length();
    int flag=true;

    if(s[0]==95 || (s[0]>=97 && s[0]<=122) || (s[0]>=65 && s[0]<=90)){
        // cout<<"Valid Variable name";

        for(int i=1;i<l;i++){
            if(s[i]==95 || (s[i]>=97 && s[i]<=122) || (s[i]>=65 && s[i]<=90) || (s[i]>=48 && s[i]<=57) ){
                continue;
            }

            else{
                flag=false;
            }
        }
    }
    else{
        cout<<"Not a valid variable name.";
        return 0;
    }

    if(flag==true){
        cout<<"Valid variable name.";
    }
    else{
        cout<<"Invalid variable name.";
    }
}