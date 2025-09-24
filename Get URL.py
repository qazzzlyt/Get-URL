import time
from urllib import request

url_list = ['https://www.round1.co.jp/yoyaku/queue/bowling/index.php?service_department_id=1&store_id=2103',
            'https://www.round1.co.jp/yoyaku/queue/karaoke/index.php?service_department_id=2&store_id=2103',
            'https://www.round1.co.jp/yoyaku/queue/billiards/index.php?service_department_id=5&store_id=2103',
            'https://www.round1.co.jp/yoyaku/queue/darts/index.php?service_department_id=4&store_id=2103']
run_interval = 600  # in seconds
run_hour = 720
str_begin = 'fas fa-diamond red'
str_end = 'javascript:void(0)'

run_times = int(run_hour * 3600 / run_interval)

for i in range(0, run_times):
    for url in url_list:
        content = request.urlopen(url).read().decode('utf-8')
        k = content.find(str_begin)
        content = content[k:]
        k = content.find(str_end)
        content = content[:k]
        open('output.txt', 'a').write('###### ' + time.strftime('%Y-%m-%d %H:%M:%S', time.localtime()) + '\n' + '###### ' + url + '\n' + content + '\n')
    time.sleep(run_interval)

open('output.txt', 'a').write('###### ' + time.strftime('%Y-%m-%d %H:%M:%S', time.localtime()) + '\n' + '###### Done')