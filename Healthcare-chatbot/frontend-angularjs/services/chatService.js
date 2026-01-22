angular.module('ecommerceChatbot')
    .service('ChatService', ['$http', function ($http) {
        var apiUrl = 'http://localhost:8000/api/chat';

        this.sendMessage = function (message) {
            return $http.post(apiUrl, { message: message });
        };
    }]);
