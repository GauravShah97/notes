# Factory Patterns
**Creational** patterns that move object creation out of the code that uses the objects.

![A client asking a factory for a shape](../../diagrams/factory.svg)

# Why they exist
- The client depends on an interface, not on concrete classes.
- Creation logic is kept in one place.

# Three related ideas
| Name | What it is |
|---|---|
| **Simple factory** | One class picks which object to create from an input. |
| **Factory Method** | A superclass declares a creation method, and subclasses decide what it creates. |
| **Abstract Factory** | An interface that creates a whole family of related objects. |

# Simple factory: shapes
```java
public interface Shape {
    void draw();
}

public class Circle implements Shape {
    public void draw() {
        System.out.println("Drawing a Circle");
    }
}

public class Rectangle implements Shape {
    public void draw() {
        System.out.println("Drawing a Rectangle");
    }
}

public class Triangle implements Shape {
    public void draw() {
        System.out.println("Drawing a Triangle");
    }
}

public class ShapeFactory {
    public Shape getShape(String shapeType) {
        if (shapeType == null) return null;
        if (shapeType.equalsIgnoreCase("CIRCLE")) {
            return new Circle();
        } else if (shapeType.equalsIgnoreCase("RECTANGLE")) {
            return new Rectangle();
        } else if (shapeType.equalsIgnoreCase("TRIANGLE")) {
            return new Triangle();
        }
        return null;
    }
}

public class Main {
    public static void main(String[] args) {
        ShapeFactory factory = new ShapeFactory();

        Shape shape1 = factory.getShape("CIRCLE");
        shape1.draw();  // Output: Drawing a Circle

        Shape shape2 = factory.getShape("RECTANGLE");
        shape2.draw();  // Output: Drawing a Rectangle

        Shape shape3 = factory.getShape("TRIANGLE");
        shape3.draw();  // Output: Drawing a Triangle
    }
}
```

# Abstract Factory: a family of UI parts
```java
interface Button { String render(); }
interface Checkbox { String toggle(boolean on); }

interface UiFactory {
    Button button();
    Checkbox checkbox();
}

class WebFactory implements UiFactory {
    public Button button() { return () -> "<button>OK</button>"; }
    public Checkbox checkbox() { return on -> "<input type=checkbox" + (on ? " checked>" : ">"); }
}

class TerminalFactory implements UiFactory {
    public Button button() { return () -> "[ OK ]"; }
    public Checkbox checkbox() { return on -> on ? "[x]" : "[ ]"; }
}

class Screen {
    static String draw(UiFactory ui) {          // never names a concrete class
        return ui.button().render() + " " + ui.checkbox().toggle(true);
    }
}
```

# When to use them
- The exact type is decided at runtime.
- Creating the object is complex and should be hidden.
- Related objects must be used together.

# When to avoid them
- A plain constructor is clear enough.

# Practical applications
- Database drivers, UI toolkits, parsers chosen by file type.

# Design points to know
- **Open/Closed**: a simple factory with an if chain must be edited for every new type. A map of creators, or Factory Method, avoids that.
- **Unknown input**: throw a clear error rather than return null.

> Remember: A factory returns an interface.
