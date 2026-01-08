import java.util.*;;

public class merge {

    public static void mergeArray(int num1[], int n, int num2[], int m) {
        int j = 0;
        int i = 0;
        int k = 0;
        int temp[] = new int[m + n];
        while (i < n && j < m) {
            if (num1[i] <= num2[j]) {
                temp[k] = num1[i];
                i++;
            } else {
                temp[k] = num2[j];
                j++;
            }
            k++;
        }
        while (i < n) {
            temp[k] = num1[i];
            i++;
            k++;
        }
        while (j < m) {
            temp[k] = num2[j];
            j++;
            k++;
        }
        System.out.println("Merge array: ");
        for (int x : temp) {
            System.out.print(x + " ");
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.println("Enter the length of first array: ");
        int n = sc.nextInt();
        int num1[] = new int[n];
        System.out.println("Enter the element of first array: ");
        for (int i = 0; i < n; i++) {
            num1[i] = sc.nextInt();
        }
        System.out.println("Enter the length of Second array: ");
        int m = sc.nextInt();
        int num2[] = new int[m];
        System.out.println("Enter the element of second array: ");
        for (int i = 0; i < m; i++) {
            num2[i] = sc.nextInt();
        }
        mergeArray(num1, n, num2, m);
    }
}