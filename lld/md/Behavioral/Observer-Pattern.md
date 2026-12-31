# Observer Pattern
A **behavioral** pattern in which a **subject** automatically notifies a list of **observers** when its state changes.

![A weather station notifying two displays](../../diagrams/observer.svg)

# Why it exists
- An object can notify others without knowing their concrete classes.
- It gives a publish and subscribe mechanism inside an application.

# The parts
- **Subject** (publisher): keeps the observers and lets them attach and detach.
- **Observer** (subscriber): the interface called on a change.
- **Concrete subject**: holds the state.
- **Concrete observers**: react to the change.

# Example: a weather station
```java
public interface Observer {
    void update(float temperature);
}

public interface Subject {
    void registerObserver(Observer o);
    void removeObserver(Observer o);
    void notifyObservers();
}

import java.util.ArrayList;
import java.util.List;

public class WeatherStation implements Subject {
    private List<Observer> observers = new ArrayList<>();
    private float temperature;

    public void setTemperature(float temperature) {
        this.temperature = temperature;
        notifyObservers(); // state changed, notify
    }

    public float getTemperature() {
        return temperature;
    }

    @Override
    public void registerObserver(Observer o) {
        observers.add(o);
    }

    @Override
    public void removeObserver(Observer o) {
        observers.remove(o);
    }

    @Override
    public void notifyObservers() {
        for (Observer o : observers) {
            o.update(temperature);
        }
    }
}

public class PhoneDisplay implements Observer {
    private Subject weatherStation;

    public PhoneDisplay(Subject weatherStation) {
        this.weatherStation = weatherStation;
        weatherStation.registerObserver(this); // auto-subscribe
    }

    @Override
    public void update(float temperature) {
        System.out.println("Phone Display: Temperature updated to " + temperature + "°C");
    }
}

public class WindowDisplay implements Observer {
    private Subject weatherStation;

    public WindowDisplay(Subject weatherStation) {
        this.weatherStation = weatherStation;
        weatherStation.registerObserver(this); // auto-subscribe
    }

    @Override
    public void update(float temperature) {
        System.out.println("Window Display: Temperature updated to " + temperature + "°C");
    }
}

public class Main {
    public static void main(String[] args) {
        WeatherStation station = new WeatherStation();

        PhoneDisplay phone = new PhoneDisplay(station);
        WindowDisplay window = new WindowDisplay(station);

        System.out.println("Changing temperature to 25.5...");
        station.setTemperature(25.5f);

        System.out.println("Changing temperature to 30.0...");
        station.setTemperature(30.0f);
    }
}
/*
Changing temperature to 25.5...
Phone Display: Temperature updated to 25.5°C
Window Display: Temperature updated to 25.5°C
Changing temperature to 30.0...
Phone Display: Temperature updated to 30.0°C
Window Display: Temperature updated to 30.0°C
*/
```

# When to use it
- One change must update several objects, and the set can vary.

# When to avoid it
- The order of updates matters, or updates trigger each other in chains.

# Practical applications
- User interface events, notifications, live dashboards.

# Design points to know
- **Detach**: remove observers you no longer need, or they cause memory leaks.
- **Slow observers**: they delay the others when calls are synchronous.

# Related
- HLD: [Message Queues](../../../hld/html/reliability/Message-Queues.md)

> Remember: The subject knows only the Observer interface.
