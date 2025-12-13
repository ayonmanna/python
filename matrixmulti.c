#include <stdio.h>
int main(){
    int a[2][2];
    int b[2][2];
    int c[2][2];
    printf("entr ur nos. :");
    for(int i=0;i<2;i++){

        for(int j=0;j<2;j++){
            scanf("%d",&a[i][j]);
        }
    }
    for(int i=0;i<2;i++){
        printf("\n");
        for(int j=0;j<2;j++){
            
            printf("%d ",a[i][j]);
        }
    }
     printf("entr ur nos. :");
    for(int i=0;i<2;i++){

        for(int j=0;j<2;j++){
            scanf("%d",&b[i][j]);
        }
    }
    for(int i=0;i<2;i++){
        printf("\n");
        for(int j=0;j<2;j++){
            
            printf("%d ",b[i][j]);
        }
    }
    for(int i=0;i<2;i++){
        for(int j=0;j<2;j++){
            c[i][j]=0;
            for(int k=0;k<2;k++){
                c[i][j]=a[i][k]*b[k][j]+c[i][j];
            }
        }

    }
    printf("multypli of the 2 matrix is :");
    for(int i=0;i<2;i++){
        printf("\n");
        for(int j=0;j<2;j++){
            printf("% d",c[i][j]);
        }
    }

}
