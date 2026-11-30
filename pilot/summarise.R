args <- commandArgs(trailingOnly=TRUE)
stopifnot(length(args)==2)
x <- read.csv(args[1])
stopifnot(nrow(x)==1800, all(x$total_requests-x$total_served==x$backlog),
          all(x$served<=x$capacity), all(x$requested<=250))
f <- x[x$step==19,]
stopifnot(nrow(f)==90,all(f$total_requests>0))
f$coverage <- f$total_served/f$total_requests
groups <- split(f,list(f$probability,f$capacity),drop=TRUE)
out <- do.call(rbind,lapply(groups,function(g) {
    stopifnot(nrow(g)==10,length(unique(g$seed))==10)
    data.frame(probability=g$probability[1],capacity=g$capacity[1],
      mean_coverage=mean(g$coverage),min_coverage=min(g$coverage),max_coverage=max(g$coverage),
      mean_backlog=mean(g$backlog))
}))
out <- out[order(out$probability,out$capacity),]
write.csv(out,args[2],row.names=FALSE)
print(out)
