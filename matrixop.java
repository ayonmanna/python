import java.util.*;
public class matrixop {
    public static void main(String[] args){
        Scanner scanner=new Scanner(System.in);
        System.out.println("entr row no. :");
        int r=scanner.nextInt();
        System.out.println("entr colomn no. :");
        int c=scanner.nextInt();
        int[][] mat1=new int[r][c];
        int[][] mat2=new int[r][c];
        int[][] mat3=new int[r][c];
        System.out.println("entr values for 1st matrix  :");
        for(int i=0;i<r;i++){
            for(int j=0;j<c;j++){
                mat1[i][j]=scanner.nextInt();
            }
        }
        System.out.println("entr values for 2st matrix  :");
        for(int i=0;i<r;i++){
            for(int j=0;j<c;j++){
                mat2[i][j]=scanner.nextInt();
            }
        }
        System.out.println("ur 1st matrix is :");
        for(int i=0;i<r;i++){
           
            for(int j=0;j<c;j++){
                System.out.print(mat1[i][j] + " ");
            }
            System.out.println();
        }
        System.out.println("ur 2st matrix is :");
        for(int i=0;i<r;i++){
           
            for(int j=0;j<c;j++){
                System.out.print(mat2[i][j] + " ");
            }
            System.out.println();
        }
        for(int i=0;i<r;i++){
            for(int j=0;j<c;j++){
                mat3[i][j]=0;
                for(int k=0;k<c;k++){
                    mat3[i][j]=mat1[i][k]*mat2[k][j]+mat3[i][j];
                }
            }

        }
        System.out.println("after multi :");
        for(int i=0;i<r;i++){
           
            for(int j=0;j<c;j++){
                System.out.print(mat3[i][j] + " ");
            }
            System.out.println();
        }

        scanner.close();
    }
    
}
