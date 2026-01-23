To export the created exchanges , we can go to this url:

```
http://{host}:15672/api/definitions
```

it will return a json file: [data.json](./data/data.json)

also refer the code: [export.py](./Codes/export.py)


you can use the code: [import.py](./Codes/import.py) to import the exchanges from the json file

This code mainly uses the API calls to create the exchanges, queues and bindings.
