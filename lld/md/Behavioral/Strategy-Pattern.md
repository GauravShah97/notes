# Strategy Pattern
A **behavioral** pattern that defines a family of algorithms, puts each in its own class and makes them interchangeable at runtime.

![A shopping cart using one of several payment strategies](../../diagrams/strategy.svg)

# Why it exists
- It replaces long conditionals with polymorphism.
- It favors composition over inheritance.

# The parts
- **Strategy interface**: states the goal.
- **Concrete strategies**: each implements it in its own way.
- **Context**: holds a strategy, given through a setter or the constructor, and calls it.

# Example: payment methods
```java
public interface PaymentStrategy {
    void pay(int amount);
}

public class CreditCardPayment implements PaymentStrategy {
    private String cardNumber;

    public CreditCardPayment(String cardNumber) {
        this.cardNumber = cardNumber;
    }

    public void pay(int amount) {
        System.out.println("Paid " + amount + " using Credit Card: " + cardNumber);
    }
}

public class PayPalPayment implements PaymentStrategy {
    private String email;

    public PayPalPayment(String email) {
        this.email = email;
    }

    public void pay(int amount) {
        System.out.println("Paid " + amount + " using PayPal: " + email);
    }
}

public class ShoppingCart {
    private PaymentStrategy paymentStrategy;

    public void setPaymentStrategy(PaymentStrategy strategy) {
        this.paymentStrategy = strategy;
    }

    public void checkout(int amount) {
        if (paymentStrategy == null) {
            throw new IllegalStateException("Payment strategy not set");
        }
        paymentStrategy.pay(amount);
    }
}

public class Main {
    public static void main(String[] args) {
        ShoppingCart cart = new ShoppingCart();

        // Use Credit Card
        cart.setPaymentStrategy(new CreditCardPayment("1234-5678-9876-5432"));
        cart.checkout(250);

        // Use PayPal
        cart.setPaymentStrategy(new PayPalPayment("user@example.com"));
        cart.checkout(150);
    }
}
```

# When to use it
- There are several ways to do one thing, chosen at runtime.

# When to avoid it
- There are only one or two options that rarely change.

# Practical applications
- Payment methods, discount rules, sorting and compression choices.

# Design points to know
- **Open/Closed**: a new strategy needs no change to the context.
- **Lambdas**: in Java a strategy with one method can be a lambda.

> Remember: Same goal, different ways, swappable.
