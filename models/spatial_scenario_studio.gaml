model spatial_scenario_studio

global {
    file boundary_file <- geojson_file("../outputs/studio-input/municipality.geojson", "EPSG:4326");
    geometry shape <- envelope(boundary_file);
    matrix input_parameters <- matrix(csv_file("../outputs/studio-input/parameters.csv", ",", false));
    int observed_population <- int(input_parameters[0,0]);
    int derived_population <- int(input_parameters[1,0]);
    int population <- derived_population;
    int facility_count <- 5;
    int capacity_per_site <- 15;
    float demand_probability <- 0.30;
    int horizon <- 100;
    bool pause_at_end <- true;
    string run_label <- "bound_session";
    int elapsed_cycles <- 0;
    int requested <- 0;
    int served <- 0;
    int backlog <- 0;
    int total_requests <- 0;
    int total_served <- 0;
    float coverage <- 0.0;

    init {
        create municipal_area from: boundary_file;
        create service_site number: facility_count {
            location <- any_location_in(municipal_area[0].shape);
            site_id <- int(self);
        }
        create resident number: population {
            location <- any_location_in(municipal_area[0].shape);
            service_site nearest <- service_site closest_to self;
            assigned_site <- nearest.site_id;
        }
        do export_snapshot;
    }

    reflex service_cycle when: elapsed_cycles < horizon {
        // Only mutate the current agent's attributes inside ask.
        ask resident {
            requested_now <- flip(demand_probability);
        }
        ask service_site {
            int sid <- site_id;
            demand_now <- length(resident where (each.assigned_site = sid and each.requested_now));
            queue_size <- queue_size + demand_now;
            served_now <- min([capacity_per_site, queue_size]);
            queue_size <- queue_size - served_now;
        }
        requested <- sum(service_site collect each.demand_now);
        served <- sum(service_site collect each.served_now);
        backlog <- sum(service_site collect each.queue_size);
        total_requests <- total_requests + requested;
        total_served <- total_served + served;
        coverage <- total_requests > 0 ? float(total_served) / total_requests : 0.0;
        elapsed_cycles <- elapsed_cycles + 1;
        if elapsed_cycles in [10,20,50,100] or elapsed_cycles = horizon {
            do export_snapshot;
        }
        if elapsed_cycles = horizon and pause_at_end { do pause; }
    }

    action export_snapshot {
        string prefix <- "../outputs/studio-live/" + run_label + "_cycle_" + string(elapsed_cycles);
        save resident to: prefix + "_agents.geojson" format: "geojson" crs: "EPSG:4326" attributes: ["agent_id"::int(self), "site_id"::assigned_site, "requested"::requested_now] rewrite: true;
        save service_site to: prefix + "_services.geojson" format: "geojson" crs: "EPSG:4326" attributes: ["site_id"::site_id, "demand"::demand_now, "served"::served_now, "backlog"::queue_size] rewrite: true;
        save [elapsed_cycles, requested, served, backlog, total_requests, total_served, coverage] to: prefix + "_metrics.csv" format: "csv" rewrite: true;
    }
}

species municipal_area {
    aspect default {
        draw shape color: rgb(229,233,235) border: rgb(108,125,133);
    }
}

species resident {
    int assigned_site;
    bool requested_now <- false;
    aspect default {
        draw circle(170) color: requested_now ? rgb(203,112,42) : rgb(91,126,150);
    }
}

species service_site {
    int site_id;
    int demand_now <- 0;
    int served_now <- 0;
    int queue_size <- 0;
    aspect default {
        draw circle(650) color: queue_size > 0 ? rgb(170,53,55) : rgb(33,126,111) border: #white;
        draw string(queue_size) color: #black at: location + {0,850};
    }
}

experiment spatial_studio type: gui {
    parameter "Synthetic population (scenario override)" var: population min: 1 max: 2000;
    parameter "Synthetic facilities" var: facility_count min: 1 max: 10;
    parameter "Capacity per facility" var: capacity_per_site min: 0 max: 100;
    parameter "Demand probability" var: demand_probability min: 0.0 max: 1.0;
    parameter "Horizon" var: horizon min: 10 max: 100;
    parameter "Pause at horizon" var: pause_at_end;
    parameter "Export label" var: run_label;
    output synchronized: true {
        monitor "Source population" value: observed_population;
        monitor "R-derived agents" value: derived_population;
        monitor "Active agents" value: length(resident);
        monitor "Completed cycles" value: elapsed_cycles;
        monitor "New demand" value: requested;
        monitor "Served" value: served;
        monitor "Backlog" value: backlog;
        monitor "Coverage (%)" value: coverage * 100;
        monitor "Total requests" value: total_requests;
        monitor "Total served" value: total_served;
        display "Municipal context | Synthetic service geography" type: 2d {
            species municipal_area;
            species resident;
            species service_site;
        }
        display "Service dynamics" type: 2d {
            chart "Demand, throughput and backlog" type: series {
                data "Demand" value: requested color: rgb(203,112,42);
                data "Served" value: served color: rgb(33,126,111);
                data "Backlog" value: backlog color: rgb(170,53,55);
            }
        }
        display "Coverage" type: 2d {
            chart "Cumulative coverage (%)" type: series y_range: {0,100} {
                data "Coverage" value: coverage * 100 color: rgb(91,126,150);
            }
        }
    }
}

experiment studio_check type: gui {
    parameter "Pause at horizon" var: pause_at_end;
    parameter "Export label" var: run_label;
    output {
        monitor "observed_population" value: observed_population;
        monitor "derived_population" value: derived_population;
        monitor "active_population" value: length(resident);
        monitor "elapsed_cycles" value: elapsed_cycles;
        monitor "requested" value: requested;
        monitor "served" value: served;
        monitor "backlog" value: backlog;
        monitor "total_requests" value: total_requests;
        monitor "total_served" value: total_served;
    }
}
