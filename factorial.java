import java.util.*;
public class factorial {
    public static int fact(int f){
        if (f==0 || f==1){
            return 1;
        }

        return f*fact(f-1);

    }
    public static void main(String[] args){
    Scanner scanner=new Scanner(System.in);
    System.out.println("entr ur no. :");
    int f=scanner.nextInt();
    int re=fact(f);
    System.out.println(re);

    
    scanner.close();
    }
    
}
