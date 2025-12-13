public class sumargu{
    public static void main(String[] args) {
        // Check if arguments are provided
        if (args.length == 0) {
            System.out.println("Error: No arguments provided. Please pass integer numbers as arguments.");
            return;
        }

        // Initialize the sum variable
        int sum = 0;

        try {
            // Iterate through the command-line arguments
            for (String arg : args) {
                // Convert each argument to an integer and add it to the sum
                sum += Integer.parseInt(arg);
            }

            // Print the total sum
            System.out.println("The sum of the numbers is: " + sum);
        } catch (NumberFormatException e) {
            // Handle the case where an argument is not a valid integer
            System.out.println("Error: Please provide only integer numbers as arguments.");
        }
    }
}
