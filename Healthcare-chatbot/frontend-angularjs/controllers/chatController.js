angular.module('ecommerceChatbot')
    .controller('ChatController', ['$scope', 'ChatService', function ($scope, ChatService) {
        var vm = this;
        vm.messages = [];
        vm.messageInput = '';
        vm.isLoading = false;

        vm.sendMessage = function () {
            if (!vm.messageInput) return;

            var userMsg = vm.messageInput;
            vm.messages.push({ text: userMsg, sender: 'user' });
            vm.messageInput = '';
            vm.isLoading = true;

            ChatService.sendMessage(userMsg).then(function (response) {
                vm.messages.push({ text: response.data.response, sender: 'bot' });
                vm.isLoading = false;
            }, function (error) {
                console.error('Error sending message:', error);
                vm.messages.push({ text: 'Error: Could not connect to server.', sender: 'bot' });
                vm.isLoading = false;
            });
        };
    }]);
