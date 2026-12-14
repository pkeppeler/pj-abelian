#!/bin/bash
# Service wrapper on the cloud instance (line L34). Started by systemd at every boot; reads /etc/sandpile.env.
# Runs lines/L34/cloud/job.sh, then shuts the machine down (the instance is set to terminate on shutdown).
# A watchdog counts running minutes and shuts down at MAX_HOURS whatever the job is doing. The count survives a
# stop and start (a spend-limit pause), so paused time is not charged against the limit.
set -u
export PATH=/opt/venv/bin:$PATH HOME=/root
WD=/data; mkdir -p $WD
aws s3 cp --only-show-errors /var/log/sandpile-setup.log "$BUCKET/setup.log" || true
( while :; do
    m=$(( $(cat $WD/minutes 2>/dev/null || echo 0) + 1 )); echo $m > $WD/minutes
    if [ $m -ge $(( MAX_HOURS * 60 )) ]; then
      echo "$(date -u +%FT%TZ) hard limit of $MAX_HOURS running hours reached" >> $WD/job.log
      # keep what is needed to resume elsewhere: checkpoints and markers (seeds are rebuilt, they are deterministic)
      pkill -STOP qid34
      aws s3 sync --only-show-errors $WD "$BUCKET/unfinished" --exclude "bin/*" --exclude "seedcache/*" --exclude "*/U0.int64"
      aws s3 cp --only-show-errors $WD/job.log "$BUCKET/job.log"; shutdown -h now
    fi
    sleep 60
  done ) &
rc=1
for attempt in 1 2 3; do
  # a retry plans more memory per cell, so fewer solves run at once
  BPC=$(( 10 + 2 * attempt )) /opt/repo/lines/L34/cloud/job.sh $WD $WIDTHS >> $WD/run.out 2>&1; rc=$?
  [ $rc -eq 0 ] && break
  echo "$(date -u +%FT%TZ) attempt $attempt ended with exit $rc" >> $WD/job.log
  rm -f $WD/w*/FAILED
done
aws s3 cp --only-show-errors $WD/run.out "$BUCKET/run.out" || true
aws s3 cp --only-show-errors $WD/job.log "$BUCKET/job.log" || true
shutdown -h now
