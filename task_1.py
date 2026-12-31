orig_time_string = '1h 45m,360s,25m,30m 120s,2h 60s'
total_minutes = 0

updated_time_string = orig_time_string.replace(' ', ',')

for interval in updated_time_string.split(','):
    if 'h' in interval:
        total_minutes += int(interval.replace('h','')) * 60
    elif 's' in interval:
        total_minutes += int(interval.replace('s','')) / 60
    else:
        total_minutes += int(interval.replace('m',''))

total_minutes = int(total_minutes)

print(total_minutes)