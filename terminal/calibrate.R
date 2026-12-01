args <- commandArgs(trailingOnly=TRUE)
stopifnot(length(args)==2)
x <- read.csv(args[1],colClasses=c("character","integer","integer","integer"))
stopifnot(nrow(x)==1, x$municipality_code=="0380", x$population==249726L,x$population_year==2025L,x$boundary_year==2017L)
# Synthetic abstraction, not empirical behavioural calibration.
agents <- round(x$population/1000)
stopifnot(agents==250)
write.csv(data.frame(population=x$population,agents=agents,population_year=x$population_year,boundary_year=x$boundary_year),args[2],row.names=FALSE)
cat("R computed synthetic agent count from QGIS feature:",agents,"\n")
