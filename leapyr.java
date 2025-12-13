import java.util.*;
public class leapyr {
    public static void main(String[] args){
        Scanner scanner=new Scanner(System.in);
        System.out.println("entr ur yr :");
        int yr=scanner.nextInt();
        if (yr!=0){
            if(yr%4==0 || yr%400==0){
                System.out.println("leap yr...");
            }
        }
        scanner.close();
    }
    
}
