import java.util.Scanner;
public class input {
    public static void main(String[] args){
        Scanner scanner=new Scanner(System.in);
        System.out.println("entr ur name :");
        String name=scanner.nextLine();
        System.out.println("entr ur age :");
        int age=scanner.nextInt();
        System.out.println(name);
        System.out.println(age);
        scanner.close();
        
    }

    
}
