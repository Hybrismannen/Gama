model service_capacity

global {
    int population <- 60;
    int capacity <- 12;
    float demand_probability <- 0.30;
    int requested <- 0;
    int served <- 0;
    int backlog <- 0;
    int total_requests <- 0;
    int total_served <- 0;

    init {
        create resident number: population;
    }

    reflex service_cycle {
        requested <- 0;
        served <- 0;
        ask resident {
            requested_now <- flip(demand_probability);
        }
        requested <- length(resident where each.requested_now);
        total_requests <- total_requests + requested;
        backlog <- backlog + requested;
        served <- min([capacity, backlog]);
        backlog <- backlog - served;
        total_served <- total_served + served;
    }
}

species resident {
    bool requested_now <- false;
}

experiment service type: gui {
    parameter "Population" var: population min: 1 max: 10000;
    parameter "Capacity" var: capacity min: 0 max: 10000;
    parameter "Demand probability" var: demand_probability min: 0.0 max: 1.0;
    output {
        monitor "requested" value: requested;
        monitor "served" value: served;
        monitor "backlog" value: backlog;
        monitor "total_requests" value: total_requests;
        monitor "total_served" value: total_served;
    }
}
