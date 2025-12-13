import java.util.*;
public class arry {
    public static void main(String[] args){
        Scanner scanner=new Scanner(System.in);
        int[] a=new int[2];
        System.out.println("entr ur values :");
        for(int i=0;i<2;i++){
            a[i]=scanner.nextInt();
        }
        for(int i=0;i<2;i++){
        System.out.print(a[i]+" ");
        }
        scanner.close();
    }
    
}
