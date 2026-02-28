# Setup docker locally


```
docker run -d -p 27017:27017 --restart unless-stopped --name raki-mongodb -e MONGO_INITDB_ROOT_USERNAME=admin -e MONGO_INITDB_ROOT_PASSWORD=admin mongodb/mongodb-community-server:latest
```

!!! info "Default credentials"
    username: `admin` & password: `admin`

