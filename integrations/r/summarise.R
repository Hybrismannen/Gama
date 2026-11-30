args <- commandArgs(trailingOnly=TRUE)
stopifnot(length(args) == 2)
x <- read.csv(args[1])
stopifnot(nrow(x) > 0, all(x$total_requests - x$total_served == x$backlog),
          all(x$served <= x$capacity), all(x$requested >= 0))
x <- x[x$replay == 0,]
final <- x[!duplicated(x[c("capacity","seed")], fromLast=TRUE),]
final$coverage <- ifelse(final$total_requests > 0, final$total_served/final$total_requests, NA_real_)
summary <- aggregate(cbind(backlog, coverage) ~ capacity, data=final, FUN=mean)
write.csv(summary, args[2], row.names=FALSE)
print(summary)
