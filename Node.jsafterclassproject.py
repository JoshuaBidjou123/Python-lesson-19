var http = require('http');

//create a server object:
http.createServer(function (req, res) {
    res.write('This is my first Node.js project');
    //write a response to the client
    res.end(); //end the response
}).listen(8080); //the server object listens on port 8080

var http = require('http');
var fs = require('fs')

http.createServer(function (req, res) {//Open a file on the server and return its content:fs.readFile('myfile.html', funtion(err, data) {res.writeHead(200, {'Content-Type': 'text/html'}); res.write(data); return res.end();});
}).listen(8080);

var fs = require('fs')

// create a file named mynewfile1.txt:
fs.appendFile('mynewtextfile.txt', 'This is my message in NodeJs', function(err) {if (err) throw err; console.log('Saved!');
});

var fs = require('fs');

//create an empty file named mynewfile2.txt:
fs.open('mynewfile.txt', 'W', function (err, file) {if (err) throw err; console.log('File created!');
});